import assert from 'node:assert/strict'
import * as api from './task_edit_policy.mjs'

const project = { id: 'p', ownerId: 'owner' }
const task = { projectId: 'p', authorId: 'writer', archived: false }
assert.equal(api.editStatus('writer', task, project), 200)
assert.equal(api.editStatus('owner', task, project), 200)
assert.equal(api.editStatus('reader', task, project), 403)
assert.equal(api.editStatus('owner', { ...task, archived: true }, project), 409)
assert.equal(api.editStatus('writer', task, { ...project, id: 'other' }), 403)
assert.equal(api.editStatus(null, task, project), 401)
console.log('Passed')
