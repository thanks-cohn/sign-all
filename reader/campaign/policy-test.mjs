import {verify} from './verify.mjs'
import fs from 'node:fs'
import assert from 'node:assert/strict'
const file=name=>new Uint8Array(fs.readFileSync(process.argv[2]+'/'+name))
const raw=file('signed')
async function check(anchor,crl,day=24){
  const policy={anchor:file(anchor),crl:crl&&file(crl)}
  const report=await verify(raw,policy,new Date(Date.UTC(2026,11,day,12,5)))
  assert.equal(report.identity,'unverified')
  return report.signatures[0]
}
const ok=await check('ca','good')
assert.match(ok.evidence.path,/direct/)
assert.match(ok.evidence.revocation,/not listed/)
assert.match(ok.evidence.timestamp,/RFC 3161/)
assert.equal((await check('ca','revoked')).evidence.revocation,'revoked')
assert.match((await check('ca','stale')).evidence.revocation,/stale/)
assert.equal((await check('ca')).evidence.revocation,'unknown')
assert.equal((await check('other')).evidence.path,'not established')
assert.equal((await check('ca',null,26)).signer.atCheckTime,'expired')
assert.equal((await check('ca',null,22)).signer.atCheckTime,'future')
console.log('Offline direct path, timestamp, dates and CRL controls passed')
