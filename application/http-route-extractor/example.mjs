import assert from 'node:assert/strict'
import * as api from './http_route_extractor.mjs'

const js = '\nrouter.get("/users", list)\nrouter.all("/health", check)'
assert.deepEqual(api.extractRoutes(js, 'JavaScript', 'routes.js'), [
  { method: 'GET', path: '/users', line: 2, filePath: 'routes.js' },
  { method: 'ANY', path: '/health', line: 3, filePath: 'routes.js' },
])
const python = '@api.route("/tasks", methods=["GET", "POST"])\n@api.delete("/tasks/<id>")'
assert.deepEqual(api.extractRoutes(python, 'Python', 'routes.py').map(route => route.method),
  ['GET', 'POST', 'DELETE'])
assert.deepEqual(api.extractRoutes('mux.HandleFunc("/status", check)', 'Go', 'main.go')[0],
  { method: 'ANY', path: '/status', line: 1, filePath: 'main.go' })
console.log('Passed')
