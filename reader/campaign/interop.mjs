import {verify} from './verify.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
import {createHash} from 'node:crypto'
const [file,count,expected]=process.argv.slice(2)
const data=fs.readFileSync(file)
const report=await verify(new Uint8Array(data))
assert.equal(report.sha256,createHash('sha256').update(data).digest('hex'))
assert.equal(report.signatures.length,Number(count))
assert.equal(report.identity,'unverified')
for(const signature of report.signatures)assert(signature.verdict.startsWith(expected))
console.log(file,report.verdict)
