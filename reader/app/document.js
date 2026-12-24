import {PDFDocument, PDFName, PDFDict, degrees} from './writer.mjs'
export const key = name => PDFName.of(name)

export async function writable(bytes) {
  const pdf = await PDFDocument.load(bytes.slice(), {updateMetadata:false,throwOnInvalidObject:true})
  if(pdf.isEncrypted || pdf.context.trailerInfo.Encrypt) throw Error('Encrypted document')
  for(const [,obj] of pdf.context.enumerateIndirectObjects()){
    if(!(obj instanceof PDFDict)) continue
    if(['ByteRange','Perms','XFA','DocMDP','FieldMDP','Lock','SV','JavaScript','JS','OpenAction','AA','EmbeddedFiles'].some(k=>obj.has(key(k))) ||
       ['/Sig','/DocTimeStamp'].includes(String(obj.get(key('Type')))) ||
       String(obj.get(key('FT')))==='/Sig' && obj.has(key('V')))
      throw Error('Signed, restricted or interactive document')
  }
  return pdf
}

// Map the displayed lower-left and baseline through the actual inverse viewport.
export function placement(m){
  const v = m.viewport
  const x=m.x*v.width, y=(m.y+m.h)*v.height
  const [left,bottom]=v.convertToPdfPoint(x,y)
  const [right,end]=v.convertToPdfPoint(x+m.w*v.width,y)
  const [topX,topY]=v.convertToPdfPoint(x,y-m.h*v.height)
  return {x:left,y:bottom,width:Math.hypot(right-left,end-bottom),
    height:Math.hypot(topX-left,topY-bottom),
    rotate:degrees(Math.atan2(end-bottom,right-left)*180/Math.PI)}
}

export async function serialize(s){
  const pdf = await writable(s.bytes)
  if(pdf.getPageCount()!==s.doc.numPages) throw Error('Page tree mismatch')
  const embedded = new Map()
  for(const m of s.marks){
    if(!embedded.has(m.src)) embedded.set(m.src,await pdf.embedPng(m.src))
    pdf.getPage(m.page-1).drawImage(embedded.get(m.src),placement(m))
  }
  return pdf.save({updateFieldAppearances:false})
}
