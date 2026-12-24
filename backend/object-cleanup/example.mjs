import assert from 'node:assert/strict'
import * as api from './object_cleanup.mjs'

const rows = [{ key: 'a', state: 'claimed' }, { key: 'b', state: 'pending' }]
const failed = await api.cleanup(rows, () => { throw Error('offline') }, assert.fail)
assert.equal(failed.length, 1)
const removed = []
assert.deepEqual(await api.cleanup(rows, key => removed.push(key), () => true), [])
assert.deepEqual(removed, ['a'])
console.log('Passed')
