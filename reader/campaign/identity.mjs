import {P12Signer,CryptoKeySigner} from '@libpdf/core'
import {Certificate,AttributeTypeAndValue,Extension,PKCS8ShroudedKeyBag,PFX} from 'pkijs'
import {fromBER,Utf8String,Integer,BitString} from 'asn1js'
import {describe,certificate,required} from './verify.mjs'

const algorithm={name:'RSASSA-PKCS1-v1_5',hash:'SHA-256'}
const wrap=(key,der)=>new CryptoKeySigner(key,der,'RSA',algorithm.name)
function schema(bytes){
  const parsed=fromBER(bytes)
  required(parsed.offset===bytes.length)
  return parsed.result
}
async function local(name){
  required(name.trim().length>0 && name.length<=64)
  const pair=await crypto.subtle.generateKey({...algorithm,modulusLength:3072,publicExponent:new Uint8Array([1,0,1])},false,['sign','verify'])
  const cert=new Certificate()
  cert.version=2
  const serial=crypto.getRandomValues(new Uint8Array(16))
  serial[0]=(serial[0]&127)|1
  cert.serialNumber=new Integer({valueHex:serial.buffer})
  cert.subject.typesAndValues.push(new AttributeTypeAndValue({type:'2.5.4.3',value:new Utf8String({value:name.trim()})}))
  cert.issuer=cert.subject
  cert.notBefore.value=new Date(Date.now()-60000)
  cert.notAfter.value=new Date(Date.now()+86400000)
  const bits=new BitString({valueHex:new Uint8Array([192]).buffer,unusedBits:6})
  cert.extensions=[new Extension({extnID:'2.5.29.15',critical:true,extnValue:bits.toBER(false)})]
  await cert.subjectPublicKeyInfo.importKey(pair.publicKey)
  await cert.sign(pair.privateKey,'SHA-256')
  return wrap(pair.privateKey,new Uint8Array(cert.toSchema().toBER(false)))
}

async function imported({bytes,password,format}){
  required(bytes.length<=1048576 && password.length>0)
  if(format==='p12'){
    const pfx=new PFX({schema:schema(bytes)})
    required(pfx.macData && pfx.macData.iterations<=1000000)
    return P12Signer.create(bytes,password,{buildChain:false})
  }
  const text=new TextDecoder().decode(bytes)
  const blocks=[...text.matchAll(/-----BEGIN (CERTIFICATE|ENCRYPTED PRIVATE KEY)-----([\s\w+/=]+)-----END \1-----/g)]
  required(blocks.length===2 && text.match(/-----BEGIN /g)?.length===2)
  const decode=kind=>Uint8Array.from(atob(blocks.find(b=>b[1]===kind)[2]),c=>c.charCodeAt(0))
  const bag=new PKCS8ShroudedKeyBag({schema:schema(decode('ENCRYPTED PRIVATE KEY'))})
  await bag.parseInternalValues({password:new TextEncoder().encode(password).buffer})
  const privateKey=await crypto.subtle.importKey('pkcs8',bag.parsedValue.toSchema().toBER(false),algorithm,false,['sign'])
  return wrap(privateKey,decode('CERTIFICATE'))
}

export async function unlock(options){
  const signer=options.format==='generate'?await local(options.name):await imported(options)
  required(signer.signatureAlgorithm===algorithm.name)
  const cert=certificate(signer.certificate)
  const info=await describe(cert)
  required(info.keyUse==='signing' && info.atCheckTime==='within dates')
  required(!cert.extensions?.some(e=>e.extnID==='2.5.29.19' && e.parsedValue?.cA))
  const key=await crypto.subtle.importKey('spki',cert.subjectPublicKeyInfo.toSchema().toBER(false),algorithm,false,['verify'])
  required(key.algorithm.modulusLength>=2048 && key.algorithm.modulusLength<=4096)
  const nonce=crypto.getRandomValues(new Uint8Array(32))
  const signature=await signer.sign(nonce,'SHA-256')
  required(await crypto.subtle.verify(algorithm,key,signature,nonce))
  return {signer,info}
}
