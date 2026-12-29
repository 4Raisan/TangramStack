<h1><img src="assets/banner.svg" width="100%" alt="Database Model and Schema Extractor"></h1>

Locate model declarations and table definitions in source text.

![Source text → Patterns → Evidence → Models](assets/architecture.svg)

## Use in your project

Copy [schema_model_extraction.mjs](schema_model_extraction.mjs) into your project. Call `extractModels(text, language, filePath)` with source text, a supported language name and a repository-relative path. Use the returned kind, label, ID and one-based line as graph evidence. Prisma models and enums, SQL CREATE TABLE statements, and a subset of decorated declarations in Java, Kotlin, C#, Python, TypeScript and JavaScript are supported. Regex heuristics can match text inside comments and miss dialect-specific syntax, nested decorators, quoted names containing spaces and relationship definitions.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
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
```

## Source

Adapted from [CodeWeb · app/codebase-parser.js line 374](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/codebase-parser.js#L374) by Rashen Anupama (4Raisan). Inventory T264 · [MIT license](../../LICENSE).
