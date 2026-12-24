import {verify} from './verify.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
for(const [file,state] of [['1','intact'],['2','intact'],['changed','invalid'],['signed','intact'],['unsigned','unsigned'],['fields','no embedded']]){
  const path=['1','2','changed'].includes(file)?process.argv[2]:'/tmp/sign-all-tests'
  const data=new Uint8Array(fs.readFileSync(path+'/'+file+'.pdf'))
  const report=await verify(data)
  console.log(file,report.verdict)
  assert(report.verdict.startsWith(state))
}
