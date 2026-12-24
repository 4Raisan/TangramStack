import assert from 'node:assert/strict'
import * as api from './thumbnail_refresh.mjs'

let finish
const seen = []
const picker = api.thumbnails(id => id === 1
  ? new Promise(resolve => { finish = resolve }) : 'new', (id, image) => seen.push([id, image]))
const prior = picker.refresh([1, 3])
await picker.refresh([2])
finish('old')
await prior
assert.deepEqual(seen, [[2, 'new']])
console.log('Passed')
