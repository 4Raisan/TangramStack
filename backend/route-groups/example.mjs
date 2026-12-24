import assert from 'node:assert/strict'
import * as api from './route_groups.mjs'

const routes = []
const app = { use: (path, router) => routes.push(path) }
const groups = { users: { path: '/users', load: () => () => {} } }
await api.mount(app, groups, ['users', 'users'])
assert.deepEqual(routes, ['/users'])
await assert.rejects(api.mount(app, groups, ['missing']))
console.log('Passed')
