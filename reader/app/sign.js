import {add,label,raster,remember,drawMarks} from './marks.js'
const $=id=>document.getElementById(id)
const dialog=$('signature'), pad=$('pad'), pen=pad.getContext('2d')
const storageKey='sign-all.signature'
let session, hasInk=false
function reset(){
  pen.clearRect(0,0,pad.width,pad.height)
  hasInk=false
  $('drawn').disabled=true
}
function saved(){
  $('reuse').disabled=$('forget').disabled=!localStorage.getItem(storageKey)
}
export function sign(s){
  session=s
  reset()
  saved()
  $('remember').checked=false
  dialog.showModal()
}
function place(c,kind='Signature',persist=$('remember').checked){
  if(!c)return
  add(session,c,kind)
  if(persist && kind!=='Date'){
    try{localStorage.setItem(storageKey,c.toDataURL())}
    catch{alert('Placed but could not remember signature.')}
  }
  dialog.close()
}
dialog.onclose=()=>{session=null;reset()}
$('clearPad').onclick=reset
pad.onpointerdown=e=>{
  pad.setPointerCapture(e.pointerId)
  pen.strokeStyle='#142e63'
  pen.lineCap=pen.lineJoin='round'
  pen.lineWidth=5
  pen.beginPath()
  const point=ev=>{
    const b=pad.getBoundingClientRect()
    return [(ev.clientX-b.left)*pad.width/b.width,(ev.clientY-b.top)*pad.height/b.height]
  }
  pen.moveTo(...point(e))
  pad.onpointermove=ev=>{
    pen.lineTo(...point(ev))
    pen.stroke()
    hasInk=true
    $('drawn').disabled=false
  }
  pad.onlostpointercapture=()=>pad.onpointermove=null
}
$('drawn').onclick=()=>{if(hasInk)place(pad)}
for(const [id,kind] of [['typed','Signature'],['initials','Initials'],['date','Date']])
  $(id).onclick=()=>{
    try{place(label(id==='date'?new Date().toLocaleDateString():prompt(kind),'italic 46px serif'),kind)}
    catch(error){alert(error.message)}
  }
$('forget').onclick=()=>{localStorage.removeItem(storageKey);saved()}
$('reuse').onclick=async()=>{
  const s=session,img=new Image()
  img.src=localStorage.getItem(storageKey)
  await img.decode()
  if(!s || s!==session)return
  const c=raster(img.width,img.height)
  c.getContext('2d').drawImage(img,0,0)
  place(c,'Signature',false)
}
export async function rotate(s){
  const m=s.selected
  if(!m)throw Error('Select a mark to rotate')
  const img=new Image()
  img.src=m.src
  await img.decode()
  if(s.selected!==m || !s.marks.includes(m))return
  remember(s)
  const c=raster(img.height,img.width), ctx=c.getContext('2d')
  ctx.translate(c.width,0)
  ctx.rotate(Math.PI/2)
  ctx.drawImage(img,0,0)
  const ratio=s.viewport.width/s.viewport.height
  const w=m.h/ratio,h=m.w*ratio,scale=Math.min(1,1/w,1/h)
  m.x=Math.max(0,Math.min(1-w*scale,m.x+(m.w-w*scale)/2))
  m.y=Math.max(0,Math.min(1-h*scale,m.y+(m.h-h*scale)/2))
  Object.assign(m,{w:w*scale,h:h*scale,src:c.toDataURL()})
  drawMarks(s)
}
