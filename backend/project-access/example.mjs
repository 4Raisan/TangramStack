import assert from 'node:assert/strict'
import * as api from './project_access.mjs'

const store = {
  project: id => ({ id, ownerId: 'owner' }),
  blocked: (_, user) => user === 'blocked',
  membership: (projectId, userId) => ({ projectId, userId, status: 'accepted' })
}
assert.equal(await api.accessible(store, 'p', 'blocked'), null)
assert.equal((await api.accessible(store, 'p', 'member')).id, 'p')
assert.equal(await api.accessible(store, 'p', null), null)
console.log('Passed')
