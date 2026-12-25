import assert from 'node:assert/strict'
import * as api from './orphan_dispatch.mjs'

let scans = 0
const provider = {
  async *scan() { scans++; yield { room: 'a' }; yield { room: 'other' } },
  sweep: (room, rows) => [room, rows.length]
}
assert.deepEqual(await api.cleanup(provider, ['a', 'b', 'a']), [['a', 1], ['b', 0]])
assert.equal(scans, 1)
console.log('Passed')
