import assert from 'node:assert/strict'
import * as api from './github_ownership.mjs'

const send = () => Response.json({ id: 42, private: false, owner: { id: 8 } })
assert.equal((await api.ownedRepo('42', '8', send)).id, 42)
await assert.rejects(api.ownedRepo('42', '9', send), /Ownership/)
console.log('Passed')
