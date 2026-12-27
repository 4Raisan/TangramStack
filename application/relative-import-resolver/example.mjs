import assert from 'node:assert/strict'
import * as api from './relative_import_resolver.mjs'

const files = new Set(['apps/web/package.json', 'apps/web/src/util.ts', 'apps/web/src/list/index.jsx', 'outside.ts'])
const from = 'apps/web/src/view.ts'
assert.equal(api.resolveRelativeImport(from, './util.js?raw', files), 'apps/web/src/util.ts')
assert.equal(api.resolveRelativeImport(from, '/src/list', files), 'apps/web/src/list/index.jsx')
assert.equal(api.resolveRelativeImport(from, '@/util', files), 'apps/web/src/util.ts')
assert.equal(api.resolveRelativeImport(from, '../../../../outside', files), null)
assert.equal(api.resolveRelativeImport(from, 'outside', files), null)
console.log('Passed')
