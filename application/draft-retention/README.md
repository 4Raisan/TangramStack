<h1><img src="assets/banner.svg" width="100%" alt="Draft Directory Pruning"></h1>

Reconcile saved drafts and interrupted writes on disk.

![Draft folder → Age → Retention → Prune](assets/architecture.svg)

## Use in your project

Copy [draft_retention.mjs](draft_retention.mjs) into your project. Run `pruneDrafts` in a private app-owned directory at startup, before starting any draft writers. It considers regular files named with a 32-character lowercase hexadecimal key and `.json` or `.json.tmp`. Adjust `maxDrafts`, `draftAgeMs` and `tempAgeMs` to match the recovery period you promise. Keep interrupted temporary files for the configured grace period. Filesystem errors propagate except when an entry has already disappeared.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './draft_retention.mjs'

import { mkdtemp, readdir, rm, utimes, writeFile } from 'node:fs/promises'
import { join } from 'node:path'
import { tmpdir } from 'node:os'

const directory = await mkdtemp(join(tmpdir(), 'draft-check-'))
const name = (id, suffix = '') => id.repeat(32) + '.json' + suffix
const now = Date.now()
const entries = [[name('a'), 1000], [name('b'), 5000], [name('c'), 60_000],
                 [name('d', '.tmp'), 60_000], [name('e', '.tmp'), 1000], ['notes.json', 60_000]]
try {
  for (const [filename, age] of entries) {
    const path = join(directory, filename)
    await writeFile(path, '{}')
    await utimes(path, new Date(now - age), new Date(now - age))
  }
  assert.deepEqual((await api.pruneDrafts(directory, {
    now, maxDrafts: 1, draftAgeMs: 30_000, tempAgeMs: 30_000,
  })).sort(), [name('b'), name('c'), name('d', '.tmp')])
  assert.deepEqual((await readdir(directory)).sort(), [name('a'), name('e', '.tmp'), 'notes.json'])
  assert.deepEqual(await api.pruneDrafts(join(directory, 'missing')), [])
} finally {
  await rm(directory, { force: true, recursive: true })
}
console.log('Passed')
```

## Source

Adapted from [OmniView · app/electron/main.cjs line 56](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/electron/main.cjs#L56) by Rashen Anupama (4Raisan). Inventory T120 · [MIT license](../../LICENSE).
