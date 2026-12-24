import assert from 'node:assert/strict'
import * as api from './visit_signal.mjs'

const seen = new Set()
const args = { path: '/news', client: 'visitor', secret: Buffer.alloc(32), now: 0,
  exists: path => path === '/news',
  insert: key => { if (seen.has(key)) return false; seen.add(key); return true } }
assert.ok(await api.visit(args))
assert.ok(!await api.visit(args))
assert.ok(await api.visit({ ...args, now: 86400000 }))
console.log('Passed')
