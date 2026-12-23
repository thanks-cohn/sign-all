// PDF.js may warn and omit an image instead of rejecting page.render.
// Only send a fixed signal, never document contents or the warning itself.
import './pdf.worker.min.mjs'
const report=console.warn.bind(console)
console.warn=(...args)=>{
  report(...args)
  if(/decode image|image decoding failed|unsupported image|unknown.+filter|image dimensions|JpxError|Jbig2Error|getJsInstance/i.test(String(args[0])))
    self.postMessage({incompleteImage:true})
}
