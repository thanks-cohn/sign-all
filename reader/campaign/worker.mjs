import {stage} from './sign.mjs'
import {unlock} from './identity.mjs'
let identity
import {verify} from './verify.mjs'
self.onmessage=async({data})=>{
  try{
    if(data.operation==='sign')return self.postMessage(await stage(data,identity))
    if(data.operation==='unlock'){identity=await unlock(data);return self.postMessage(identity.info)}
    if(data.operation==='verify')return self.postMessage(await verify(data.bytes,data.policy))
  }catch{}
  self.postMessage({error:'Could not inspect this file.'})
}
