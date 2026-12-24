import assert from 'node:assert/strict'
import * as api from './schedule_overlap.mjs'

const tasks = [{ start: 10, end: 20 }]
assert.ok(api.overlaps(tasks, 5, 11))
assert.ok(!api.overlaps(tasks, 20, 25))
assert.throws(() => api.overlaps(tasks, 4, 4))
console.log('Passed')
