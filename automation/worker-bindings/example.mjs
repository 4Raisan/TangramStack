import assert from 'node:assert/strict'
import * as api from './worker_bindings.mjs'

const source = { name: 'demo', d1_databases: [{ binding: 'DB' }], kv_namespaces: [{ binding: 'SESSION' }] }
const ids = { name: 'demo', database: 'db-id', namespace: 'kv-id' }
assert.equal(api.configure(source, ids).kv_namespaces[0].id, 'kv-id')
assert.equal(source.kv_namespaces[0].id, undefined)
assert.throws(() => api.configure(source, { ...ids, name: 'other' }))
console.log('Passed')
