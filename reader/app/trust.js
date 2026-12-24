const $=id=>document.getElementById(id)
export function download(blob,name){
  const link=document.createElement('a')
  link.download=name
  link.href=URL.createObjectURL(blob)
  link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),60000)
}
export async function inspect(bytes,signal){
  const worker=new Worker(new URL('./trust-worker.mjs',import.meta.url),{type:'module'})
  let timeout
  try{
    return await new Promise((resolve,reject)=>{
      timeout=setTimeout(()=>reject(Error('Verification timed out.')),30000)
      worker.onerror=()=>reject(Error('Verification unavailable.'))
      worker.onmessage=({data})=>data.error?reject(Error(data.error)):resolve(data)
      signal.addEventListener('abort',()=>reject(Error('Canceled.')),{once:true})
      worker.postMessage({operation:'verify',bytes})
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
    controller.abort()
    details.textContent=''
    report.onclick=null
  }
  dialog.showModal()
  try{
    const result=await inspect(session.bytes,controller.signal)
    if(controller.signal.aborted)return
    verdict.textContent=result.verdict+' · No independent identity assurance'
    const json=JSON.stringify(result,null,2)
    details.textContent=json
    report.hidden=false
    report.onclick=()=>download(new Blob([json],{type:'application/json'}),'verification.json')
  }catch(error){if(!controller.signal.aborted)verdict.textContent=error.message}
}
