import {evidence} from './policy.mjs'
import {PDF} from '@libpdf/core'
import {ContentInfo,SignedData,Certificate} from 'pkijs'
import {fromBER} from 'asn1js'

export const hex=b=>Array.from(b,x=>x.toString(16).padStart(2,'0')).join('')
export const digest=async b=>hex(new Uint8Array(await crypto.subtle.digest('SHA-256',b)))
export const required=ok=>{if(!ok)throw Error('Unsupported or ambiguous signature structure')}
export function certificate(bytes){
  const parsed=fromBER(bytes)
  required(parsed.offset===bytes.byteLength)
  return new Certificate({schema:parsed.result})
}
export async function describe(cert,at=new Date()){
  const usage=cert.extensions?.find(e=>e.extnID==='2.5.29.15')?.parsedValue
  const flags=usage?.valueBlock.valueHexView[0]
  const name=dn=>dn.typesAndValues.filter(a=>a.type==='2.5.4.3').map(a=>String(a.value.valueBlock.value).replace(/[\u0000-\u001f\u202a-\u202e\u2066-\u2069]/g,'')).join(', ').slice(0,150)
  return {
    subjectCN:name(cert.subject),issuerCN:name(cert.issuer),fingerprint:await digest(cert.toSchema().toBER(false)),
    notBefore:cert.notBefore.value.toISOString(),notAfter:cert.notAfter.value.toISOString(),
    atCheckTime:at<cert.notBefore.value?'future':at>cert.notAfter.value?'expired':'within dates',
    selfIssued:cert.subject.isEqual(cert.issuer),
    keyUse:usage?(flags&192?'signing':'not permitted'):'not specified'
  }
}

function rangeOf(field,bytes){
  const dict=field.getSignatureDict()
  required(['ETSI.CAdES.detached','adbe.pkcs7.detached'].includes(dict.getName('SubFilter')?.value))
  const range=dict.getArray('ByteRange').toArray().map(x=>x.value)
  const [zero,a,b,c]=range
  required(range.length===4 && range.every(Number.isSafeInteger) && zero===0 && a>0 && b>a && c>0 && b+c<=bytes.length)
  const contents=dict.getString('Contents')
  required(contents.format==='hex' && contents.bytes.length<=131072 && b-a===2+2*contents.bytes.length)
  const decode=(start,end)=>new TextDecoder('latin1').decode(bytes.subarray(start,end))
  // Cross-check the parsed CMS against the single excluded token, never scan for a replacement.
  required(decode(a,b).toLowerCase()==='<'+hex(contents.bytes)+'>' &&
    /\/Contents\s*$/.test(decode(Math.max(0,a-64),a)) && /%%EOF\s*$/.test(decode(b+c-32,b+c)))
  return {a,b,end:b+c,contents:contents.bytes}
}

async function revision(bytes,field,at,anchor,crl){
  const {a,b,end,contents}=rangeOf(field,bytes)
  const prefix=bytes.slice(0,end)
  const snapshot=await PDF.load(prefix)
  const matches=snapshot.getForm().getSignatureFields().filter(f=>f.name===field.name && f.isSigned())
  required(matches.length===1)
  const previous=rangeOf(matches[0],prefix)
  required(previous.a===a && previous.b===b && previous.end===end)
  const parsed=fromBER(contents)
  required(parsed.offset>0 && !contents.subarray(parsed.offset).some(Boolean))
  const ci=new ContentInfo({schema:parsed.result})
  required(ci.contentType==='1.2.840.113549.1.7.2')
  const cms=new SignedData({schema:ci.content})
  required(!cms.encapContentInfo.eContent && cms.signerInfos.length===1)
  const signer=cms.signerInfos[0]
  required(signer.digestAlgorithm.algorithmId==='2.16.840.1.101.3.4.2.1')
  const certs=cms.certificates.filter(cert=>cert instanceof Certificate &&
    cert.serialNumber.isEqual(signer.sid.serialNumber) && cert.issuer.isEqual(signer.sid.issuer))
  required(certs.length===1)
  const data=new Uint8Array(a+end-b)
  data.set(bytes.subarray(0,a))
  data.set(bytes.subarray(b,end),a)
  const attrs=signer.signedAttrs.attributes
  const md=attrs.filter(attr=>attr.type==='1.2.840.113549.1.9.4')
  required(md.length===1 && md[0].values.length===1)
  const intact=await digest(data)===hex(md[0].values[0].valueBlock.valueHexView)
  const valid=intact && await cms.verify({signer:0,data:data.buffer,checkChain:false})
  return {field:field.name,revisionBytes:end,revisionSHA256:await digest(prefix),
    bytesAdded:bytes.length-end,modifications:end===bytes.length?'none after revision':'later bytes, permissions not assessed',
    evidence:await evidence(certs[0],signer,anchor,crl,at),signer:await describe(certs[0],at),contentDigest:intact?'matches':'mismatch',
    cms:valid?'verified':'failed',verdict:valid&&intact?'intact, untrusted':'invalid'}
}

export async function verify(bytes,policy={},now=new Date()){
  const report={engine:'LibPDF 0.5.4 / PKI.js 3.4.3',policy:'Offline integrity v1',anchors:'none',
    checked:now.toISOString(),sha256:await digest(bytes),size:bytes.length,verdict:'indeterminate',
    chain:'not validated',identity:'unverified',revocation:'unknown',timestamp:'not validated',
    limits:'Editable evidence. No legal or change-permission assessment. Reopen the original, click Verify and compare SHA-256 and revisions.',signatures:[]}
  try{
    const anchor=policy.anchor?certificate(policy.anchor):null
    if(anchor){
      report.policy='User-selected direct issuer v1'
      report.anchors=await digest(policy.anchor)
      report.chain='see per-signature evidence, no institutional designation'
      if(policy.crl)report.crlSHA256=await digest(policy.crl)
    }
    required(bytes.length<=25*1024*1024)
    const pdf=await PDF.load(bytes)
    required(!pdf.isEncrypted)
    const fields=pdf.getForm()?.getSignatureFields()||[]
    const signed=fields.filter(f=>f.isSigned())
    report.unsignedFields=fields.length-signed.length
    const markers=new TextDecoder('latin1').decode(bytes).match(/\/ByteRange\b/g)||[]
    required(markers.length===signed.length && signed.length<=8)
    for(const f of signed)report.signatures.push(await revision(bytes,f,now,anchor,policy.crl))
    const results=report.signatures.sort((x,y)=>x.revisionBytes-y.revisionBytes)
    if(!results.length)report.verdict=fields.length?'unsigned fields':'no embedded signatures detected'
    else if(results.some(r=>r.verdict==='invalid'))report.verdict='invalid'
    else if(!results.at(-1).bytesAdded)report.verdict='intact signed ranges, untrusted'
  }catch{report.reason='Unsupported, encrypted, malformed or ambiguous input. No assurance.'}
  return report
}
