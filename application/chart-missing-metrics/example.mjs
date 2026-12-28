import assert from 'node:assert/strict'
import * as api from './chart_missing_metrics.mjs'

const complete = { cost: 0, score: 14 };
const incomplete = [{ score: 9 }, { cost: 1, score: null }, { cost: Infinity, score: 4 }];
assert.deepEqual(api.chartPoints([...incomplete, complete], 'cost', 'score'), {
  points: [{ row: complete, x: 0, y: 14 }], emptyMessage: null,
});
assert.match(api.chartPoints(incomplete, 'cost', 'score').emptyMessage, /No results/);
console.log('Passed')
