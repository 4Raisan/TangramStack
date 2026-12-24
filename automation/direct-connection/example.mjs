import assert from 'node:assert/strict'
import * as api from './direct_connection.mjs'

const pooled = 'postgresql://db-pooler.region.neon.tech/app?sslmode=require'
assert.equal(api.directUrl(pooled), 'postgresql://db.region.neon.tech/app?sslmode=require')
assert.equal(api.directUrl(pooled, 'postgres://localhost/app'), 'postgres://localhost/app')
console.log('Passed')
