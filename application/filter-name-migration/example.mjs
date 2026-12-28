import assert from 'node:assert/strict'
import * as api from './filter_name_migration.mjs'

const names = ['A2', 'B'];
const aliases = new Map([['A1', 'A2']]);
const saved = { order: ['B', 'A1', 'obsolete', 'A2'], visible: ['A1', 'A2'], theme: 'dark' };
assert.deepEqual(api.migrateFilters(saved, names, aliases), {
  order: ['B', 'A2'], visible: ['A2'], theme: 'dark',
});
assert.deepEqual(api.migrateFilters({ visible: [] }, names).visible, []);
assert.deepEqual(api.migrateFilters(null, names).visible, names);
console.log('Passed')
