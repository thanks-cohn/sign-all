import {getDocument, GlobalWorkerOptions, TextLayer} from './pdf.min.mjs'
const local = path => new URL(path, import.meta.url).href
GlobalWorkerOptions.workerSrc = local('worker.js')
const $ = s => document.querySelector(s)
const stage = $('section'), rail = $('aside')
const status = message => $('footer').textContent = message
let current, pending, generation = 0, render, searchId = 0

async function paint(page, scale) {
  const viewport = page.getViewport({scale})
  if (!(viewport.width * viewport.height <= 16000000 && Math.max(viewport.width,viewport.height)<=8192))
    throw Error('Page too large. Reduce zoom.')
  const canvas = document.createElement('canvas')
  canvas.width = Math.ceil(viewport.width)
  canvas.height = Math.ceil(viewport.height)
  const task = page.render({canvas, viewport})
  return {canvas, task, viewport}
}

async function show(session, number, mode, hit) {
  if (!session || number < 1 || number > session.doc.numPages || !Number.isInteger(number)) return
  const ticket = ++generation
  ++searchId
  render?.cancel()
  status('Rendering page '+number+'…')
  try {
    const page = await session.doc.getPage(number)
    if (ticket !== generation) return
    const unit = page.getViewport({scale:1})
    const width = (stage.clientWidth-32)/unit.width
    const scale = mode==='width'?width:mode==='fit'?Math.min(width,(stage.clientHeight-32)/unit.height):mode
    const {canvas,task,viewport} = await paint(page,scale)
    render = task
    const sheet = document.createElement('div')
    sheet.className = 'sheet'
    sheet.style.width = canvas.width+'px'
    const layer = document.createElement('div')
    layer.className = 'textLayer'
    layer.style.setProperty('--total-scale-factor',scale*page.userUnit)
    sheet.append(canvas,layer)
    await task.promise
    if (ticket !== generation) return
    const text = new TextLayer({container:layer, viewport,textContentSource:page.streamTextContent()})
    await text.render()
    if (ticket !== generation) return
    if (session !== current) {
      current?.task.destroy()
      current = session
      $('#signedDownload').hidden=true
      $('#receipt').hidden=true
      $('#receipt').open=false
      $('#staged').textContent=''
      $('#secure').textContent='Secure Sign'
      $('#secure').hidden=!session.safe
      $("#verify").disabled=false
      pending = null
      $('#name').textContent = session.name
      $('#query').value = ''
      thumbnails(session)
    }
    Object.assign(session,{number,scale,viewport,hit})
    stage.replaceChildren(sheet)
    stage.scrollTop = stage.scrollLeft = 0
    $('#jump').value = number
    $('#jump').max = session.doc.numPages
    $('#count').textContent = '/ '+session.doc.numPages
    $('#zoom').textContent = Math.round(scale*100)+'%'
    rail.querySelector('.current')?.classList.remove('current')
    const button = rail.children[number-1]
    button.classList.add('current')
    button.scrollIntoView({block:'nearest'})
    if (hit) {
      const span = text.textDivs[hit.index]
      if(span) { span.dataset.hit = ''; span.scrollIntoView({block:'center'}) }
    }
    session.selected=null
    $('#forms').hidden=!session.hasForm
    $('#edit').hidden=!session.safe
    drawMarks(session)
    if(session.incomplete)return status('Image decoding incomplete • Editing disabled')
    status('Page '+number+' • '+(session.safe?'Offline':'Read only • '+session.reason))
    return true
  } catch (error) {
    if (ticket===generation) status('Cannot display page. '+error.message)
  } finally {
    if (session!==current && session===pending) {pending=null; session.task.destroy()}
  }
}

let observer
function thumbnails(session) {
  observer?.disconnect()
  rail.replaceChildren()
  let chain = Promise.resolve()
  observer = new IntersectionObserver(entries=>{
    for (const {target,isIntersecting} of entries) if(isIntersecting){
      observer.unobserve(target)
      chain = chain.then(async()=>{
        if(current!==session) return
        const page = await session.doc.getPage(+target.textContent)
        const unit = page.getViewport({scale:1})
        const {canvas,task} = await paint(page,68/Math.max(unit.width,unit.height))
        await task.promise
        if(current===session) target.prepend(canvas)
      }).catch(()=>target.title='Preview unavailable')
    }
  },{root:rail})
  for(let i=1;i<=session.doc.numPages;i++){
    const button = document.createElement('button')
    button.textContent = i
    button.style.minHeight = '100px'
    button.onclick = ()=>show(current,i,current.scale)
    rail.append(button)
    observer.observe(button)
  }
}

async function openFile(file,internal=false,dirty=false) {
  if(!internal && (busy || $('dialog[open]') || ((current?.dirty || current?.marks.length) && !confirm('Discard unsaved edits?'))))return
  if (!file) return
  lock()
  const ticket = ++generation
  ++searchId
  render?.cancel()
  pending?.task.destroy()
  pending = null
  status('Opening…')
  let task
  try {
    if(file.size>50*1024*1024) throw Error('50 MiB limit')
    const bytes = new Uint8Array(await file.arrayBuffer())
    if(ticket!==generation) return
    task = getDocument({data:bytes.slice(),useWasm:false,isEvalSupported:false,stopAtErrors:true,
      cMapUrl:local('cmaps/'),standardFontDataUrl:local('standard_fonts/'),wasmUrl:local('decoders/'),
      useWorkerFetch:true,enableXfa:false})
    const session = pending = {dirty,task,name:file.name,bytes}
    task.promise.catch(()=>{})
    // PDF.js 6.5.438 exposes the owned PDFWorker on the loading task.
    // Refuse a fallback to main-thread parsing.
    await task._worker.promise
    if(!(task._worker.port instanceof Worker))throw Error('PDF worker unavailable')
    task._worker.port.addEventListener('message',event=>{
      if(!event.data?.incompleteImage)return
      session.incomplete=true
      session.safe=false
      if(current===session){
        $('#edit').hidden=true
        status('Image decoding incomplete • Editing disabled')
      }
    })
    session.doc = await task.promise
    if(ticket!==generation) {task.destroy();return}
    if(session.doc.numPages>500) throw Error('500 page limit')
    Object.assign(session,{marks:[],undo:[]})
    try{
      if(await session.doc.getPermissions())throw Error('Restricted PDF')
      const pdf=await writable(bytes)
      session.hasForm=pdf.catalog.has(key('AcroForm'))
      session.safe=!session.incomplete
    }catch(error){session.reason=error.message}
    if(ticket!==generation){task.destroy();return}
    return await show(session,1,'fit')
  } catch(error) {
    task?.destroy()
    if(ticket===generation){pending=null;status('Cannot open PDF. '+error.message)}
  }
}
async function find() {
  const s = current, query = $('#query').value.trim().toLowerCase()
  if(!s || !query) return
  const id = ++searchId
  status('Searching…')
  try{
    for(let i=0;i<=s.doc.numPages;i++){
      const n = (s.number+i-1)%s.doc.numPages+1
      const {items} = await (await s.doc.getPage(n)).getTextContent()
      if(id!==searchId) return
      const index = items.filter(x=>x.str).findIndex((x,j)=>
        (i || s.hit?.query!==query || j>s.hit.index) && x.str.toLowerCase().includes(query))
      if(index>=0) return show(s,n,s.scale,{query,index})
    }
    status('No matching text • Scans require OCR')
  }catch{if(id===searchId)status('Search failed')}
}
$('#open').onclick = ()=>$('#file').click()
$('#file').onchange = e=>{openFile(e.target.files[0]);e.target.value=''}
window.ondragover = e=>e.preventDefault()
window.ondrop = e=>{e.preventDefault();openFile(e.dataTransfer.files[0])}
$('#about').onclick = ()=>$('dialog').showModal()
$('#jump').onchange = e=>current && show(current,+e.target.value,current.scale)
$('#find').onclick = find
$('#query').onkeydown = e=>{if(e.key==='Enter')find()}
for(const [id,step] of [['prev',-1],['next',1]])
  $('#'+id).onclick = ()=>current && show(current,current.number+step,current.scale)
for(const mode of ['fit','width','plus','minus'])
  $('#'+mode).onclick = ()=>current && show(current,current.number,
    mode==='plus'?current.scale*1.2:mode==='minus'?Math.max(.1,current.scale/1.2):mode)
window.onkeydown = e=>{
  if(busy || $('dialog[open]')) return
  if(e.ctrlKey && e.key==='f'){e.preventDefault();$('#query').focus()}
  if(e.target.tagName!=='INPUT' && ['ArrowLeft','ArrowRight'].includes(e.key))
    $(e.key==='ArrowLeft'?'#prev':'#next').click()
}

import {key,writable,serialize} from './document.js'
import {drawMarks,remember,highlight,ink,add,label,picture} from './marks.js'
let busy=false
function action(id,run){
  $('#'+id).onclick=async()=>{
    if(!current?.safe || busy || pending)return
    try{await run(current)}catch(e){status(e.message)}
  }
}
action('text',s=>add(s,label(prompt('Text overlay')),'Text'))
let importing=false, persist=false
action('image',()=>{importing=false;persist=false;$('#picture').click()})
$('#picture').onchange=async e=>{
  const file=e.target.files[0],ticket=generation
  e.target.value=''
  if(!file)return
  try{
    const c=await picture(file)
    if(ticket===generation && !busy){
      add(current,c,importing?'Signature':'Image')
      if(importing && persist)localStorage.setItem('sign-all.signature',c.toDataURL())
    }
  }catch(e){if(ticket===generation)status(e.message)}
}
$('#highlight').onmousedown=e=>e.preventDefault()
action('highlight',highlight)
action('ink',ink)
action('delete',s=>{
  remember(s)
  s.marks=s.marks.filter(m=>m!==s.selected)
  drawMarks(s)
})
action('undo',s=>{s.marks=s.undo.pop()||[];s.selected=null;drawMarks(s)})
action('cancel',s=>{s.undo=[];s.marks=[];drawMarks(s)})
window.addEventListener('keydown',e=>{
  if(e.key==='Escape' && current){current.selected=null;drawMarks(current)}
})
window.onbeforeunload=e=>{if((current?.dirty || current?.marks.length)){e.preventDefault();e.returnValue=true}}

async function transaction(s,produce,download){
  busy=true
  document.body.inert=true
  ++generation
  ++searchId
  render?.cancel()
  status('Preparing copy…')
  try{
    const bytes=await produce()
    if(!s.safe)throw Error('Incomplete document. Export refused.')
    const file=new File([bytes],s.name,{type:'application/pdf'})
    if(!await openFile(file,true,!download) || !current.safe)return
    if(download){
      const a=document.createElement('a')
      a.href=URL.createObjectURL(file)
      a.download=s.name.replace(/\.pdf$/i,'')+'-Sign-All.pdf'
      a.click()
      setTimeout(()=>URL.revokeObjectURL(a.href),60000)
      status('Copy prepared • Check Downloads')
    }
  }finally{document.body.inert=false;busy=false}
}
action('save',s=>transaction(s,()=>serialize(s),true))
import {sign,rotate} from './sign.js'
action('sign',sign)
action('rotateMark',rotate)
$('#import').onclick=()=>{
  importing=true
  persist=$('#remember').checked
  $('#signature').close()
  $('#picture').click()
}

import {change} from './pages.js'
const organizer=$('#organize')
action('pages',s=>{
  if(s.marks.length)throw Error('Save a copy or cancel pending marks before using Pages.')
  $('#pageInfo').textContent='Page '+s.number+' of '+s.doc.numPages+' · Plain PDFs only. Choose Save a copy after changing pages. Extract replaces the working view.'
  organizer.showModal()
})
organizer.onclose=()=>{
  for(const a of $('#parts').children)URL.revokeObjectURL(a.href)
  $('#parts').replaceChildren()
}
for(const op of ['turn','remove','move','extract']){
  action(op,s=>{
    const value=op==='move'?prompt('Destination page'):op==='extract'?prompt('Pages to keep, e.g. 2-4'):true
    if(!value || (op==='remove' && !confirm('Remove page '+s.number+' from the working copy?')))return
    organizer.close()
    return transaction(s,()=>change(s,op,value),false)
  })
}
action('merge',()=>$('#second').click())
$('#second').onchange=e=>{
  const other=e.target.files[0]
  e.target.value=''
  if(!other)return
  organizer.close()
  transaction(current,()=>change(current,'merge',other),false).catch(e=>status(e.message))
}
action('split',async s=>{
  busy=true
  $('#split').disabled=true
  try{
    const parts=await change(s,'split')
    if(!organizer.open || current!==s)return
    parts.forEach((part,i)=>{
      const a=document.createElement('a')
      a.href=URL.createObjectURL(new Blob([part],{type:'application/pdf'}))
      a.download='Sign-All-part-'+(i+1)+'.pdf'
      a.textContent='Download part '+(i+1)
      $('#parts').append(a)
    })
  }catch(error){organizer.close();throw error}
  finally{busy=false}
})
organizer.addEventListener('close',()=>$('#split').disabled=false)

import {controls} from './forms.js'
action('forms',async s=>{
  if(s.marks.length)throw Error('Save or cancel pending marks before filling forms.')
  const form=await controls(s)
  if(s!==current || pending || busy || s.marks.length)return
  const dialog=$('#fields')
  $('#controls').replaceChildren(form.container)
  dialog.onclose=()=>{$('#controls').replaceChildren();$('#applyFields').onclick=null}
  action('applyFields',()=>{
    dialog.close()
    return transaction(s,form.apply,false)
  })
  dialog.showModal()
})

import {review,lock,prepare,download} from './trust.js'
$('#verify').onclick=()=>{if(current && !pending && !busy)review(current)}

$('#secure').onclick=async()=>{
  const s=current,ticket=generation
  if(!s || busy || pending || (!s.safe && !s.prepared) || s.incomplete)return
  if(s.dirty || s.marks.length)return status('Save a copy first, then review the committed pages.')
  if(s.bytes.length>24000000 || s.doc.numPages>100)return status('Secure Sign supports up to 24 MB and 100 pages.')
  busy=true
  const valid=()=>ticket===generation && s===current && !s.incomplete
  try{
    status('Checking pages before signing…')
    for(let n=1;n<=s.doc.numPages;n++){
      const page=await s.doc.getPage(n)
      const unit=page.getViewport({scale:1})
      const preview=await paint(page,Math.min(1,512/Math.max(unit.width,unit.height)))
      await preview.task.promise
      preview.canvas.width=0
      if(!valid())throw Error('Incomplete or changed document. Signing stopped.')
    }
    const result=await prepare(s,valid)
    if(!result)return status('Signing canceled.')
    const file=new File([result.bytes],s.name.replace(/\.pdf$/i,'')+'-signed.pdf',{type:'application/pdf'})
    if(!await openFile(file,true))return
    current.prepared=result.sha256
    $('#staged').textContent=result.sha256
    $('#receipt').hidden=false
    current.signatureCount=result.count
    $('#secure').textContent='Add signer'
    $('#secure').hidden=result.count>=4
    $('#signedDownload').hidden=false
    $('#signedDownload').focus()
    status('Signed copy prepared • Verify before sharing')
  }catch(error){status(error.message)}
  finally{busy=false}
}
$('#signedDownload').onclick=()=>{
  if(!current?.prepared || busy || pending)return
  download(new Blob([current.bytes],{type:'application/pdf'}),current.name)
  status('Download requested. Check Downloads. You can retry without signing again.')
}
