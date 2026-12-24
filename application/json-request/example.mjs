import assert from 'node:assert/strict'
import * as api from './json_request.mjs'

const parse = data => { if (typeof data.id !== 'number') throw Error('Bad ID'); return data.id }
assert.equal(await api.request('/item', parse, {}, () => Response.json({ id: 2 })), 2)
await assert.rejects(api.request('/item', parse, {}, () => new Response('', { status: 404 })), /404/)
console.log('Passed')
