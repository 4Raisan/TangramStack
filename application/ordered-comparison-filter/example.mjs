import assert from 'node:assert/strict'
import * as api from './ordered_comparison_filter.mjs'

const one = { name: 'a', value: 1 };
const two = { name: 'b', value: 2 };
const groups = [[one, two, { name: 'b', value: 3 }], [one, { name: 'c' }], []];
assert.deepEqual(api.compareRows(groups, ['b', 'c', 'a', 'b'], ['a', 'b'], row => row.name),
  [[two, one], [one], []]);
console.log('Passed')
