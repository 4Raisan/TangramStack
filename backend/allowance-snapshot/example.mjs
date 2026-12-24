import assert from 'node:assert/strict'
import * as api from './allowance_snapshot.mjs'

const plans = () => [{ category: 'jobs', limit: 5 }, { category: 'jobs', limit: 3 }]
const used = () => new Map([['jobs', 6]])
assert.equal((await api.snapshot(7, plans, used))[0].remaining, 2)
console.log('Passed')
