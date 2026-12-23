import assert from 'node:assert/strict'
import {placement} from '../build/sign-all/document.js'
for(const scale of [0.6,1,2.5]){
  const mappings=[
    [(x,y)=>[10+x,580-y],50,328,0],
    [(x,y)=>[10+y,20+x],190,76,90],
    [(x,y)=>[410-x,20+y],370,272,180],
    [(x,y)=>[410-y,580-x],230,524,-90],
  ]
  for(const [i,[map,x,y,angle]] of mappings.entries()){
    const width=i%2?560:400,height=i%2?400:560
    const viewport={width:width*scale,height:height*scale,convertToPdfPoint:(a,b)=>map(a/scale,b/scale)}
    const m=placement({viewport,x:.1,y:.25,w:.3,h:.2})
    for(const [a,b] of [[m.x,x],[m.y,y],[m.width,width*.3],[m.height,height*.2],[m.rotate.angle,angle]])
      assert.ok(Math.abs(a-b)<1e-6)
  }
}
console.log('12 viewport transforms passed')
