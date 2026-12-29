import assert from 'node:assert/strict'
import * as api from './package_dependencies.mjs'

const manifest = JSON.stringify({
  dependencies: { 'example-ui': '^2.0.0' },
  devDependencies: { 'example-build': 'workspace:*', invalid: true },
  peerDependencies: { 'example-ui': '>=2' },
  optionalDependencies: ['ignored']
})
assert.deepEqual(api.packageDependencies(manifest), [
  { name: 'example-ui', version: '^2.0.0', group: 'dependencies' },
  { name: 'example-build', version: 'workspace:*', group: 'devDependencies' },
  { name: 'example-ui', version: '>=2', group: 'peerDependencies' }
])
assert.deepEqual(api.packageDependencies('null'), [])
assert.deepEqual(api.packageDependencies('{'), [])
console.log('Passed')
