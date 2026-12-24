import {unlock} from './identity.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
for(const {pfx,password,pem} of JSON.parse(fs.readFileSync(0,'utf8'))){
  for(const [format,data] of [['p12',pfx],['pem',pem]]){
    const bytes=new Uint8Array(Buffer.from(data,'base64'))
    const {info}=await unlock({format,bytes,password})
    assert.equal(info.keyUse,'signing')
    await assert.rejects(unlock({format,bytes,password:password+'x'}))
    await assert.rejects(unlock({format,bytes:bytes.slice(0,100),password}))
  }
}
console.log('Identity positive, password and malformed cases passed')
