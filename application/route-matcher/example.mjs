import assert from 'node:assert/strict'
import * as api from './route_matcher.mjs'

assert.ok(api.matches('/users/:id', '/users/42/?tab=all'))
assert.ok(api.matches('/posts/[slug]', '/posts/news'))
assert.ok(!api.matches('/users/:id', '/users/42/photo'))
assert.ok(!api.matches('/users/1', '/users/2'))
console.log('Passed')
