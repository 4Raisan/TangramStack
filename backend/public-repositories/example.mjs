import assert from 'node:assert/strict'
import * as api from './public_repositories.mjs'

const repo = { name: 'example', private: false, owner: { login: 'Demo' } }
const items = await api.repositories(path => {
  assert.match(path, /page=2&per_page=30/)
  return [repo, { ...repo, private: true }, { ...repo, owner: { login: 'other' } }]
}, 'demo', 2)
assert.deepEqual(items, [repo])
console.log('Passed')
