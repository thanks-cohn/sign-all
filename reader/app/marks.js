const $ = selector=>document.querySelector(selector)
const limit = (n,max)=>Math.max(0,Math.min(n,max))
export function raster(w,h){
  const c=document.createElement('canvas')
  c.width=Math.ceil(w)
  c.height=Math.ceil(h)
  return c
}
export function label(value,font='48px sans-serif'){
  if(!value?.trim())return
  const c=raster(1,88), ctx=c.getContext('2d')
  ctx.font=font
  c.width=Math.ceil(ctx.measureText(value).width)+30
  if(c.width>4096) throw Error('Use a shorter label')
  ctx.font=font
  ctx.fillStyle='#152e66'
  ctx.fillText(value,15,59)
  return c
}
export async function picture(file){
  if(!['image/jpeg','image/png'].includes(file.type)||file.size>6000000)throw Error('Choose a PNG or JPEG under 6 MB')
  const decoder=new ImageDecoder({data:await file.arrayBuffer(),type:file.type})
  try{
    await decoder.tracks.ready
    const {image}=await decoder.decode({frameIndex:0})
    if(image.displayWidth*image.displayHeight>12000000)throw Error('Image exceeds 12 MP')
    const scale=Math.min(1,1800/Math.max(image.displayWidth,image.displayHeight))
    const c=raster(image.displayWidth*scale,image.displayHeight*scale)
    c.getContext('2d').drawImage(image,0,0,c.width,c.height)
    image.close()
    return c
  }finally{decoder.close()}
}

export function remember(s){
  s.undo.push(s.marks.map(m=>({...m})))
  if(s.undo.length>30)s.undo.shift()
}
export function drawMarks(s){
  const sheet=$('.sheet')
  sheet.querySelectorAll('.mark,.drawing').forEach(el=>el.remove())
  $('#name').textContent=(s.dirty||s.marks.length?'● Unsaved · ':'')+s.name
  $('#undo').disabled=!s.undo.length
  $('#delete').disabled=!s.marks.includes(s.selected)
  for(const m of s.marks){
    if(m.page!==s.number)continue
    const el=document.createElement('div')
    el.className='mark'+(s.selected===m?' selected':'')
    const img=new Image()
    img.src=m.src
    img.alt=m.kind
    el.append(img,document.createElement('i'))
    sheet.append(el)
    const position=()=>Object.assign(el.style,{left:m.x*100+'%',top:m.y*100+'%',width:m.w*100+'%',height:m.h*100+'%'})
    position()
    el.onpointerdown=e=>{
      e.preventDefault()
      const resize=e.target.tagName==='I'
      const start={...m}
      let moved=false
      s.selected=m
      el.setPointerCapture(e.pointerId)
      el.onpointermove=ev=>{
        if(!moved){remember(s);moved=true}
        const dx=(ev.clientX-e.clientX)/sheet.clientWidth, dy=(ev.clientY-e.clientY)/sheet.clientHeight
        if(resize){
          const factor=Math.min((1-start.x)/start.w,(1-start.y)/start.h,Math.max(.08,1+dx/start.w))
          m.w=start.w*factor;m.h=start.h*factor
        }else{
          m.x=limit(start.x+dx,1-m.w);m.y=limit(start.y+dy,1-m.h)
        }
        position()
      }
      el.onlostpointercapture=()=>{el.onpointermove=null;if(sheet.isConnected)drawMarks(s)}
    }
  }
}
export function add(s,c,kind,box){
  if(!c)return
  const {width,height}=s.viewport
  const ratio=c.height/c.width*width/height
  const w=Math.min(kind==='Text'?c.width/(3*width/s.scale):.3,.6,.6/ratio)
  const h=w*ratio
  remember(s)
  s.selected={src:c.toDataURL(),kind,page:s.number,viewport:s.viewport,x:(1-w)/2,y:(1-h)/2,w,h,...box}
  s.marks.push(s.selected)
  drawMarks(s)
}
export function highlight(s){
  const selection=getSelection()
  if(selection.isCollapsed || !$('.textLayer').contains(selection.anchorNode))
    throw Error('Select original text first')
  const b=$('.sheet').getBoundingClientRect()
  const c=raster(1,1),ctx=c.getContext('2d')
  ctx.fillStyle='#ffce005e'
  ctx.fillRect(0,0,1,1)
  const rects=Array.from(selection.getRangeAt(0).getClientRects()).filter(r=>r.width&&r.height)
  if(rects.length>100)throw Error('Select fewer lines')
  for(const r of rects)add(s,c,'Highlight',{x:(r.left-b.left)/b.width,y:(r.top-b.top)/b.height,w:r.width/b.width,h:r.height/b.height})
  selection.removeAllRanges()
}
export function ink(s){
  drawMarks(s)
  const sheet=$('.sheet'),c=raster(sheet.clientWidth,sheet.clientHeight)
  c.className='drawing'
  sheet.append(c)
  const ctx=c.getContext('2d')
  ctx.lineWidth=3;ctx.lineCap='round';ctx.strokeStyle='#163eb0'
  c.onpointerdown=e=>{
    c.setPointerCapture(e.pointerId)
    ctx.beginPath()
    ctx.moveTo(e.offsetX,e.offsetY)
    let l=e.offsetX,r=l,t=e.offsetY,b=t
    c.onpointermove=ev=>{
      const x=ev.offsetX,y=ev.offsetY
      l=Math.min(l,x);r=Math.max(r,x);t=Math.min(t,y);b=Math.max(b,y)
      ctx.lineTo(x,y);ctx.stroke()
    }
    c.onpointerup=()=>{
      c.remove()
      if(r===l && b===t)return
      l=Math.max(0,l-3);t=Math.max(0,t-3)
      const mark=raster(Math.min(c.width,r+3)-l,Math.min(c.height,b+3)-t)
      mark.getContext('2d').drawImage(c,-l,-t)
      add(s,mark,'Ink',{x:l/c.width,y:t/c.height,w:mark.width/c.width,h:mark.height/c.height})
    }
  }
}
