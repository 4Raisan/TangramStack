import assert from 'node:assert/strict'
import * as api from './schema_model_extraction.mjs'

const schema = '// Source\r\n\r\nmodel Customer {}\r\nenum Status {}\r\n'
const results = api.extractModels(schema, 'Prisma', 'db/schema.prisma')
assert.deepEqual(results, [
  { id: 'schema:model:Customer:db/schema.prisma', kind: 'model', label: 'Customer', group: 'data', line: 3 },
  { id: 'schema:enum:Status:db/schema.prisma', kind: 'enum', label: 'Status', group: 'data', line: 4 }
])
assert.equal(api.extractModels('create table if not exists [invoice] (id int);', 'SQL', 'a.sql')[0].label, 'invoice')
assert.equal(api.extractModels('@Entity()\nexport class Invoice {}', 'TypeScript', 'a.ts')[0].line, 1)
assert.deepEqual(api.extractModels('class Helper {}', 'TypeScript', 'a.ts'), [])
console.log('Passed')
