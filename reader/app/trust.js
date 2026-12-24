const $=id=>document.getElementById(id)
export function download(blob,name){
  const link=document.createElement('a')
  link.download=name
  link.href=URL.createObjectURL(blob)
  link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),60000)
}
export async function inspect(bytes,signal,policy){
  const worker=new Worker(new URL('./trust-worker.mjs',import.meta.url),{type:'module'})
  let timeout
  try{
    return await new Promise((resolve,reject)=>{
      timeout=setTimeout(()=>reject(Error('Verification timed out.')),30000)
      worker.onerror=()=>reject(Error('Verification unavailable.'))
      worker.onmessage=({data})=>data.error?reject(Error(data.error)):resolve(data)
      signal.addEventListener('abort',()=>reject(Error('Canceled.')),{once:true})
      worker.postMessage({operation:'verify',bytes,policy})
    })
  }finally{clearTimeout(timeout);worker.terminate()}
}
export async function review(session){
  const dialog=$('review'),controller=new AbortController()
  const verdict=$('verdict'),details=$('details'),report=$('report')
  verdict.textContent='Checking signature ranges…'
  details.textContent=''
  report.hidden=true
  dialog.onclose=()=>{
    $('verify').focus()
    controller.abort()
    details.textContent=''
    report.onclick=null
  }
  dialog.showModal()
  const clearPolicy=()=>{
    report.hidden=true
    report.onclick=null
    details.textContent=''
    verdict.textContent='Select Check to recalculate.'
  }
  $('rootCert').onchange=$('crl').onchange=clearPolicy
  dialog.addEventListener('close',()=>{
    $('rootCert').value=$('crl').value=''
    $('compare').onclick=null
  },{once:true})
  $('compare').onclick=()=>run(true)
  await run(false)
  async function run(selected){
  clearPolicy()
  const inputs=['compare','rootCert','crl'].map($)
  inputs.forEach(el=>el.disabled=true)
  try{
    const policy={}
    if(selected){
      for(const [id,prop] of [['rootCert','anchor'],['crl','crl']]){
        const file=$(id).files[0]
        if(!file && id==='crl')continue
        if(!file || file.size>1048576)throw Error('Choose a DER issuer. Each file must be under 1 MiB.')
        policy[prop]=new Uint8Array(await file.arrayBuffer())
      }
    }
    verdict.textContent='Checking offline…'
    const result=await inspect(session.bytes,controller.signal,policy)
    if(controller.signal.aborted)return
    verdict.textContent=result.verdict+' · No independent identity assurance'
    const json=JSON.stringify(result,null,2)
    details.textContent=json
    report.hidden=false
    report.onclick=()=>download(new Blob([json],{type:'application/json'}),'verification.json')
  }catch(error){if(!controller.signal.aborted)verdict.textContent=error.message}
  finally{inputs.forEach(el=>el.disabled=false)}
  }
}

let vault,person,timer,rejectPending,attempt=0
const identityInfo=$('identityInfo')
function clearInputs(){
  for(const id of ['credential','passphrase','localName'])$(id).value=''
}
export function lock(){
  if($("intent").open)$("intent").close()
  rejectPending?.()
  rejectPending=null
  attempt++
  clearTimeout(timer)
  vault?.terminate()
  vault=person=null
  clearInputs()
  $('identity').textContent='Identity'
  identityInfo.textContent='Locked'
}
function arm(){
  clearTimeout(timer)
  timer=setTimeout(lock,180000)
}
export function request(worker,data){
  return new Promise((resolve,reject)=>{
    const fail=()=>reject(Error('Operation refused. Check password, certificate, validity and file format.'))
    rejectPending=fail
    worker.onerror=fail
    worker.onmessage=({data})=>data.error?fail():resolve(data)
    worker.postMessage(data)
  })
}
async function loadIdentity(generate){
  const file=$('credential').files[0],password=$('passphrase').value,name=$('localName').value
  lock()
  const ticket=attempt
  identityInfo.textContent='Inspecting…'
  try{
    if(!generate && (!file || file.size>1048576 || !password))throw Error('Select a protected file up to 1 MiB and enter its password.')
    const bytes=generate?null:new Uint8Array(await file.arrayBuffer())
    if(ticket!==attempt)return
    vault=new Worker(new URL('./trust-worker.mjs',import.meta.url),{type:'module'})
    timer=setTimeout(lock,30000)
    const format=generate?'generate':/\.pem$/i.test(file.name)?'pem':'p12'
    const info=await request(vault,{operation:'unlock',format,name,bytes,password})
    if(ticket!==attempt)return
    person=info
    arm()
    $('identity').textContent='Lock / Identity'
    identityInfo.textContent='Unlocked • untrusted\n'+JSON.stringify(info,null,2)
  }catch(error){
    if(ticket===attempt){lock();identityInfo.textContent=error.message}
  }
}
$('identity').onclick=()=>$('vault').showModal()
$('vault').onclose=()=>{clearInputs();if(!person)lock()}
$('lock').onclick=lock
$('unlock').onclick=()=>loadIdentity(false)
$('createLocal').onclick=()=>loadIdentity(true)
document.addEventListener('visibilitychange',()=>{if(document.hidden)lock()})
window.addEventListener('pagehide',lock)
window.addEventListener('blur',()=>{if(vault)lock()})
lock()

async function hash(bytes){
  const result=await crypto.subtle.digest('SHA-256',bytes)
  return Array.from(new Uint8Array(result),b=>b.toString(16).padStart(2,'0')).join('')
}
export async function prepare(session,stillCurrent){
  if(!person)throw Error('Open Identity to unlock a signing identity for this tab.')
  const ticket=attempt
  const approval={sha256:await hash(session.bytes),fingerprint:person?.fingerprint,
    appearance:'invisible',field:'Certified'+((session.signatureCount||0)+1),previous:session.prepared}
  const valid=()=>ticket===attempt && stillCurrent() && !session.incomplete && !session.marks.length
  if(!valid())throw Error('Revision changed. Review again.')
  const dialog=$('intent')
  $('binding').textContent=[session.name,session.doc.numPages+' pages',person.subjectCN,
    'Identity unverified · '+person.atCheckTime,'Credential SHA-256 '+approval.fingerprint,
    'Revision SHA-256 '+approval.sha256,'Field '+approval.field].join('\n')
  const agreed=await new Promise(resolve=>{
    $('approve').onclick=()=>{resolve(true);dialog.close()}
    dialog.onclose=()=>{resolve(false);$('approve').onclick=null}
    dialog.showModal()
  })
  if(!agreed || !valid())return
  try{
    const result=await request(vault,{operation:'sign',bytes:session.bytes,approval})
    if(await hash(result.bytes)!==result.sha256 || !valid())throw Error('Signing interrupted. Original retained.')
    return result
  }finally{lock()}
}

globalThis.chrome?.runtime?.onMessage?.addListener(message=>{
  if(message?.type==='lock-identities' && vault)lock()
})
const tabFence=new BroadcastChannel('sign-all-lock')
tabFence.onmessage=()=>{if(vault)lock()}
tabFence.postMessage('lock')
