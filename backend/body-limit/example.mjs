import assert from 'node:assert/strict'
import * as api from './body_limit.mjs'

const post = () => new Request('https://example.org', { method: 'POST', body: 'abc' })
assert.equal((await api.limitedBody(post(), 3)).length, 3)
await assert.rejects(api.limitedBody(post(), 2), { status: 413 })
console.log('Passed')
