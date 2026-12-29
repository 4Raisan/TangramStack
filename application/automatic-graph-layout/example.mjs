import assert from 'node:assert/strict'
import * as api from './automatic_graph_layout.mjs'

const nodes = [
  { id: 'customer', kind: 'model' },
  { id: 'service', source: { path: 'src/customer-service.js' } },
  { id: 'products', kind: 'route' },
  { id: '__proto__', kind: 'route' }
]
const size = { width: 150, height: 52 }
const options = { dimensions: () => size }
const baseline = api.computeLayout({ nodes }, options)
const positions = { customer: baseline.positions.service }
const layout = api.computeLayout({ nodes, positions }, options)
assert.deepEqual(layout, api.computeLayout({ nodes: [...nodes].reverse(), positions }, options))
assert.deepEqual(layout.positions.customer, baseline.positions.service)
assert.notDeepEqual(layout.positions.service, baseline.positions.service)
assert.ok(Number.isFinite(layout.positions.__proto__.x))
assert.equal(Object.keys(layout.layerRadii).length, 3)
const points = Object.values(layout.positions)
for (const [index, a] of points.entries()) {
  for (const b of points.slice(index + 1)) {
    assert.ok(Math.abs(a.x - b.x) >= size.width || Math.abs(a.y - b.y) >= size.height)
  }
}
assert.throws(() => api.computeLayout({ nodes }, { gap: 0 }), RangeError)
console.log('Passed')
