// Offline evidence for a deliberately narrow, direct issuer profile.
// Never promote a chain or timestamp check to an identity verdict.
import {CertificateChainValidationEngine,CertificateRevocationList,ContentInfo,SignedData} from 'pkijs'
import {fromBER} from 'asn1js'

const ext=(cert,id)=>cert.extensions?.find(e=>e.extnID===id)?.parsedValue
export async function evidence(cert,signer,anchor,crl,now){
  const result={path:'no selected issuer',revocation:'unknown',timestamp:'absent'}
  const tokens=signer.unsignedAttrs?.attributes.filter(a=>a.type==='1.2.840.113549.1.9.16.2.14')||[]
  if(tokens.length)result.timestamp='present, not validated'
  if(!anchor)return result
  result.path='not established'
  if(!ext(anchor,'2.5.29.19')?.cA || !(ext(anchor,'2.5.29.15')?.valueBlock.valueHexView[0]&4))return result
  if(now<anchor.notBefore.value || now>anchor.notAfter.value)return result
  if(tokens.length===1 && tokens[0].values.length===1){
    try{
      const token=new SignedData({schema:new ContentInfo({schema:tokens[0].values[0]}).content})
      if(token.encapContentInfo.eContentType==='1.2.840.113549.1.9.16.1.4' && token.signerInfos.length===1){
        const proof=await token.verify({signer:0,data:signer.signature.valueBlock.valueHex,checkChain:true,
          trustedCerts:[anchor],extendedMode:true})
        const eku=proof.signerCertificate.extensions.find(e=>e.extnID==='2.5.29.37')
        if(proof.signatureVerified && proof.signerCertificateVerified && proof.date<=now &&
           eku?.critical && eku.parsedValue?.keyPurposes.join()==='1.3.6.1.5.5.7.3.8'){
          result.timestamp='RFC 3161 imprint, CMS and path checked. TSA revocation unknown.'
          result.tokenTime=proof.date.toISOString()
        }
      }
    }catch{result.timestamp='invalid or unsupported token or path'}
  }
  if(cert.subject.isEqual(cert.issuer) || !cert.issuer.isEqual(anchor.subject))return result
  const chain=new CertificateChainValidationEngine({trustedCerts:[anchor],certs:[cert],checkDate:now})
  if(!(await chain.verify()).result || !(await cert.verify(anchor)))return result
  result.path='direct path to selected issuer at check time'
  if(!crl)return result
  result.revocation='unsupported or invalid CRL'
  try{
    const asn=fromBER(crl)
    if(asn.offset!==crl.length)return result
    const list=new CertificateRevocationList({schema:asn.result})
    if(!list.issuer.isEqual(anchor.subject) || !list.nextUpdate || list.crlExtensions ||
       !(ext(anchor,'2.5.29.15').valueBlock.valueHexView[0]&2) ||
       !await list.verify({issuerCertificate:anchor}))return result
    if(list.thisUpdate.value>now || list.nextUpdate.value<=now)result.revocation='stale or future CRL'
    else result.revocation=list.isCertificateRevoked(cert)?'revoked':'not listed on supplied CRL only'
  }catch{}
  return result
}
