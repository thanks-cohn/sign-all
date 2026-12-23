// Adapted from PDFCraft processors/merge, split, rotate and organize.
import {PDFDocument,degrees} from './writer.mjs'
import {writable,key} from './document.js'
async function plain(bytes){
  const doc=await writable(bytes)
  if(['AcroForm','Outlines','Names','Dests','StructTreeRoot','OCProperties','PageLabels','Collection','Threads'].some(name=>doc.catalog.has(key(name))) ||
      doc.getPages().some(page=>page.node.Annots()?.size()))
    throw Error('Pages requires a plain PDF without forms, annotations, bookmarks or complex structure.')
  return doc
}
async function append(target,doc,indices){
  for(const page of await target.copyPages(doc,indices))target.addPage(page)
}
async function subset(doc,indices){
  if(!indices.length)throw Error('Must keep at least one page')
  const output=await PDFDocument.create()
  await append(output,doc,indices)
  return output
}
export async function change(session,op,value){
  const doc=await plain(session.bytes)
  const indices=doc.getPageIndices(), n=session.number-1
  if(indices.length!==session.doc.numPages)throw Error('Page tree mismatch')
  if(op==='turn'){
    const page=doc.getPage(n)
    page.setRotation(degrees((page.getRotation().angle+90)%360))
    return doc.save()
  }
  if(op==='remove')indices.splice(n,1)
  if(op==='move'){
    const to=Number(value)
    if(!Number.isInteger(to)||to<1||to>indices.length)throw Error('Enter a valid destination page')
    indices.splice(n,1)
    indices.splice(to-1,0,n)
  }
  if(op==='extract'){
    const match=/^(\d+)(?:-(\d+))?$/.exec(value.trim())
    if(!match)throw Error('Use a page or range such as 2-4')
    const first=+match[1],last=+(match[2]||first)
    if(!first||last<first||last>indices.length)throw Error('Invalid page range')
    return (await subset(doc,indices.slice(first-1,last))).save()
  }
  if(op==='split'){
    const left=await subset(doc,indices.slice(0,n+1))
    const right=await subset(doc,indices.slice(n+1))
    return [await left.save(),await right.save()]
  }
  const out=await subset(doc,indices)
  if(op==='merge'){
    if(value.size+session.bytes.length>50*1024*1024)throw Error('Combined file exceeds 50 MiB')
    const other=await plain(new Uint8Array(await value.arrayBuffer()))
    if(indices.length+other.getPageCount()>500)throw Error('Combined document exceeds 500 pages')
    await append(out,other,other.getPageIndices())
  }
  return out.save()
}
