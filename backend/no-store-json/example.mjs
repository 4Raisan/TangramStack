import assert from 'node:assert/strict'
import * as api from './no_store_json.mjs'

const res = {
  writeHead(code, headers) { this.code = code; this.headers = headers },
  end(body) { this.body = body }
}
assert.throws(() => api.sendJson(res, 200, undefined))
assert.equal(res.code, undefined)
api.sendJson(res, 201, { ok: true })
assert.equal(res.headers['Cache-Control'], 'no-store')
assert.deepEqual(JSON.parse(res.body), { ok: true })
console.log('Passed')
