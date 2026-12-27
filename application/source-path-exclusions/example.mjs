import assert from 'node:assert/strict'
import * as api from './source_path_exclusions.mjs'

const ignored = api.sourcePathFilter(['scratch'])
assert.equal(ignored('app\\Node_Modules\\dep.js'), true)
assert.equal(ignored('app/.env.local'), true)
assert.equal(ignored('app/theme.css.map'), true)
assert.equal(ignored('scratch/file.js'), true)
assert.equal(ignored('app/node_modules-utils.js'), false)
assert.equal(ignored('../app/main.js'), true)
console.log('Passed')
