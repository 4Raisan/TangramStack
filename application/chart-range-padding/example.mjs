import assert from 'node:assert/strict'
import * as api from './chart_range_padding.mjs'

assert.deepEqual(api.paddedDomain([0, 0], { lower: 0 }), [0, 0.01]);
assert.deepEqual(api.paddedDomain([100], { lower: 0, upper: 100 }), [97, 100]);
assert.deepEqual(api.paddedDomain([-2, 2]), [-2.48, 2.48]);
assert.throws(() => api.paddedDomain([]), RangeError);
console.log('Passed')
