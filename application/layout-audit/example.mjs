import assert from 'node:assert/strict'
import * as api from './layout_audit.mjs'

const box = { id: 'a', x: 0, y: 0, width: 5, height: 5 }
const boxes = [box, { ...box, x: 5, id: 'b' }, { ...box, x: 8, id: 'c' }]
assert.deepEqual(api.audit(boxes, 10, 10), { outside: ['c'], overlaps: [['b', 'c']] })
console.log('Passed')
