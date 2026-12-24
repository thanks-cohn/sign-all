import {PDF,P12Signer} from '@libpdf/core'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const [src,out]=process.argv.slice(2)
let data=new Uint8Array(fs.readFileSync(src))
const identities=JSON.parse(fs.readFileSync(0,'utf8'))
for(const [index,{pfx,password}] of identities.entries()){
  const pdf=await PDF.load(data)
  assert.equal(pdf.canSaveIncrementally(),null)
  const signer=await P12Signer.create(new Uint8Array(Buffer.from(pfx,'base64')),password,{buildChain:false})
  const {bytes,warnings}=await pdf.sign({signer,fieldName:'Signer'+(index+1),level:'B-B',digestAlgorithm:'SHA-256',subFilter:'ETSI.CAdES.detached'})
  assert.deepEqual(bytes.subarray(0,data.length),data)
  fs.writeFileSync(out+'/'+(index+1)+'.pdf',bytes)
  console.log(JSON.stringify({size:bytes.length,warnings:warnings.length,rss:process.memoryUsage().rss}))
  data=bytes
}
