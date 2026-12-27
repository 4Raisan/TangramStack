<h1><img src="assets/banner.svg" width="100%" alt="Dropped Directory Reader"></h1>

Convert a browser file or directory drop into relative-path records for local processing.

![Drop → Directory → Files → Records](assets/architecture.svg)

## Use in your project

Copy [dropped_directory_reader.mjs](dropped_directory_reader.mjs) into your project. Call from a browser drop handler while DataTransfer is readable. Directory traversal needs webkitGetAsEntry. Platforms without it use FileList and may omit directory contents. Pass an ignore predicate for source exclusions. Files above maxFileBytes are represented with empty text and their actual size. The reader keeps accepted records in memory and exposes read errors.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './dropped_directory_reader.mjs'

const file = (name, text) => ({ name, size: text.length, text: async () => text })
const entry = source => ({ name: source.name, isFile: true, file: callback => callback(source) })
const batches = [[entry(file('a.txt', 'A'))], [entry(file('b.txt', 'long'))], []]
const directory = {
  name: 'folder', isDirectory: true,
  createReader: () => ({ readEntries: callback => callback(batches.shift()) }),
}
const transfer = { items: [
  { kind: 'file', webkitGetAsEntry: () => directory },
  { kind: 'file', getAsFile: () => file('c.txt', 'C') },
] }
assert.deepEqual(await api.recordsFromDrop(transfer, { maxFileBytes: 1 }), [
  { path: 'folder/a.txt', bytes: 1, text: 'A' },
  { path: 'folder/b.txt', bytes: 4, text: '' },
  { path: 'c.txt', bytes: 1, text: 'C' },
])
assert.deepEqual(await api.recordsFromDrop({ files: [file('local.txt', 'local')] }), [
  { path: 'local.txt', bytes: 5, text: 'local' },
])
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/app.js line 451](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/app.js#L451) by Rashen Anupama (4Raisan). Inventory T177 · [MIT license](../../LICENSE).
