import assert from 'node:assert/strict'
import * as api from './landscape_variation.mjs'

function trees(seed) {
  const sample = api.variation(seed)
  return Array.from({ length: 12 }, () => ({ x: sample() * 800, height: 40 + 60 * sample() }))
}
assert.deepEqual(trees(7), trees(7))
assert.notDeepEqual(trees(7), trees(8))
assert.throws(() => api.variation(-1))
console.log('Passed')
