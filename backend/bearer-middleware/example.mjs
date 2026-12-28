import assert from 'node:assert/strict'
import * as api from './bearer_middleware.mjs'

const res = { setHeader() {}, status(code) { return { json: () => code } } }
const next = () => 200
const auth = api.bearer(async value => value === 'sample' ? { id: 7 } : null)
const req = { headers: { authorization: 'Bearer sample' } }
assert.equal(await auth(req, res, next), 200)
assert.equal(req.user.id, 7)
assert.equal(await auth({ headers: {} }, res, next), 401)
assert.equal(await auth({ headers: { authorization: 'Bearer invalid' } }, res, next), 401)
const offline = api.bearer(async () => { throw new Error('offline') })
assert.equal(await offline(req, res, next), 503)
console.log('Passed')
