import assert from 'node:assert/strict'
import * as api from './python_import_resolver.mjs'

const files = new Set(['src/pkg/__init__.py', 'src/pkg/sub/__init__.py', 'src/pkg/db.py', 'lib/fallback.py'])
const from = 'src/pkg/sub/main.py'
assert.equal(api.resolvePythonImport(from, '..db', files), 'src/pkg/db.py')
assert.equal(api.resolvePythonImport(from, '.', files), 'src/pkg/sub/__init__.py')
assert.equal(api.resolvePythonImport(from, 'pkg', files), 'src/pkg/__init__.py')
assert.equal(api.resolvePythonImport(from, 'fallback', files), 'lib/fallback.py')
assert.equal(api.resolvePythonImport(from, '...pkg', files), null)
console.log('Passed')
