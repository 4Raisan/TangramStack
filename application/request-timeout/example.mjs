import assert from 'node:assert/strict'
import * as api from './request_timeout.mjs'

const slow = (_, { signal }) => new Promise((resolve, reject) => {
  signal.addEventListener('abort', () => reject(signal.reason))
})
await assert.rejects(api.request('/status', {}, 5, slow), /timed out/)
assert.equal(await api.request('/status', {}, 100, () => 200), 200)
console.log('Passed')
