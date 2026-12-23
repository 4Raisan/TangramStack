import assert from 'node:assert/strict'
import * as api from './prisma_deploy.mjs'

const run = (exe, args) => {
  assert.deepEqual(args.slice(1), ['migrate', 'deploy'])
  return { status: 0 }
}
assert.equal(api.deploy('.', run, 'cli.js'), 0)
assert.throws(() => api.deploy('.', () => ({ status: 1 }), 'cli.js'), /failed/)
console.log('Passed')
