import assert from 'node:assert/strict'
import * as api from './api_client.mjs'

const request = api.client('https://example.org/', (url, init) => init)
assert.equal((await request('items', { data: [1] })).body, '[1]')
assert.equal((await request('items', { data: new FormData() })).headers.has('Content-Type'), false)
await assert.rejects(request('//other.example/'), /origin/)
console.log('Passed')
