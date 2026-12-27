import assert from 'node:assert/strict'
import * as api from './frontend_call_finder.mjs'

const lines = [
  'fetch("/api/tasks?limit=10")',
  'fetch("/api/" + suffix)',
  'fetch("/api/tasks", { method: "POST", body: JSON.stringify(data) })',
  'axios.delete("/api/tasks/3#details")',
  'fetch("//other.example/tasks")',
  'fetch("/api/tasks", { method: verb })',
]
assert.deepEqual(api.findFrontendCalls(lines.join('\n')).map(({ path, method, line }) => [path, method, line]), [
  ['/api/tasks', 'GET', 1],
  ['/api/tasks', 'POST', 3],
  ['/api/tasks/3', 'DELETE', 4],
  ['/api/tasks', 'ANY', 6],
])
console.log('Passed')
