import {PDF} from '@libpdf/core'
import {verify,required,digest} from './verify.mjs'

// A distinct incremental transaction. No pdf-lib save and no online issuer discovery.
export async function stage({bytes,approval},identity){
  required(approval.sha256===await digest(bytes) && approval.fingerprint===identity.info.fingerprint)
  required(approval.appearance==='invisible' && Date.now()<Date.parse(identity.info.notAfter))
  const before=await verify(bytes)
  required(before.verdict==='no embedded signatures detected')
  const fieldName='Certified1'
  required(fieldName===approval.field)
  const pdf=await PDF.load(bytes)
  required(!pdf.isEncrypted && !pdf.canSaveIncrementally())
  const result=await pdf.sign({signer:identity.signer,level:'B-B',fieldName,
    subFilter:'ETSI.CAdES.detached',digestAlgorithm:'SHA-256'})
  required(!result.warnings.length && result.bytes.length>bytes.length)
  required(bytes.every((b,i)=>result.bytes[i]===b))
  const after=await verify(result.bytes)
  required(after.signatures.length===1 && after.verdict==='intact signed ranges, untrusted')
  const last=after.signatures.at(-1)
  required(last.field===fieldName && last.signer.fingerprint===approval.fingerprint && last.bytesAdded===0)
  return {bytes:result.bytes,sha256:after.sha256}
}
