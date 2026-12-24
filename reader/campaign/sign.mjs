import {PDF} from '@libpdf/core'
import {verify,required,digest} from './verify.mjs'

// A distinct incremental transaction. No pdf-lib save and no online issuer discovery.
export async function stage({bytes,approval},identity){
  required(approval.sha256===await digest(bytes) && approval.fingerprint===identity.info.fingerprint)
  required(approval.appearance==='invisible' && Date.now()<Date.parse(identity.info.notAfter))
  const before=await verify(bytes)
  // Co-sign only a revision produced by this tab, never arbitrary signed input.
  if(before.signatures.length){
    required(approval.previous===before.sha256 && before.signatures.length<4)
    required(before.verdict==='intact signed ranges, untrusted')
    required(before.signatures.every(r=>r.signer.fingerprint!==approval.fingerprint))
  }else required(before.verdict==='no embedded signatures detected' && !approval.previous)
  const fieldName='Certified'+(before.signatures.length+1)
  required(fieldName===approval.field)
  const pdf=await PDF.load(bytes)
  required(!pdf.isEncrypted && !pdf.canSaveIncrementally())
  const result=await pdf.sign({signer:identity.signer,level:'B-B',fieldName,
    subFilter:'ETSI.CAdES.detached',digestAlgorithm:'SHA-256'})
  required(!result.warnings.length && result.bytes.length>bytes.length)
  required(bytes.every((b,i)=>result.bytes[i]===b))
  const after=await verify(result.bytes)
  required(after.signatures.length===before.signatures.length+1 && after.verdict==='intact signed ranges, untrusted')
  for(const [i,old] of before.signatures.entries()){
    const check=after.signatures[i]
    required(check.revisionSHA256===old.revisionSHA256 && old.signer.fingerprint===check.signer.fingerprint)
  }
  const last=after.signatures.at(-1)
  required(last.field===fieldName && last.signer.fingerprint===approval.fingerprint && last.bytesAdded===0)
  return {bytes:result.bytes,sha256:after.sha256,count:after.signatures.length}
}
