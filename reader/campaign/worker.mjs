import {verify} from './verify.mjs'
self.onmessage=async({data})=>{
  try{
    if(data.operation==='verify')return self.postMessage(await verify(data.bytes))
  }catch{}
  self.postMessage({error:'Could not inspect this file.'})
}
