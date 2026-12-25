<h1><img src="assets/banner.svg" width="100%" alt="Recent File Persistence"></h1>

Write history through a temporary file and rename it to protect the previous list.

![History → Write → Temporary → Replace](assets/architecture.svg)

## Use in your project

Copy [recent_file_persistence.mjs](recent_file_persistence.mjs) into your project. Create one store per history path in the desktop main process. Pass `save` an array of serializable records and await it before quitting. `load` returns an empty list for a missing file and surfaces malformed data or permission failures. Protect the app data directory because recent paths may be sensitive. Same-filesystem rename protects readers from partial writes. Use a single writer. A terminated process can leave a `.recent-` staging directory, and power-loss durability depends on your filesystem.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './recent_file_persistence.mjs'

import { mkdtemp, mkdir, readdir, rm, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const folder = await mkdtemp(join(tmpdir(), 'recent-check-'))
try {
  const target = join(folder, 'history.json')
  const store = api.recentStore(target)
  assert.deepEqual(await store.load(), [])
  await mkdir(target)
  await assert.rejects(store.save([{ id: 'blocked' }]))
  await rm(target, { recursive: true })
  await Promise.all([store.save([{ id: 'a' }]), store.save([{ id: 'b' }])])
  assert.deepEqual(await api.recentStore(target).load(), [{ id: 'b' }])
  assert.deepEqual(await readdir(folder), ['history.json'])
  await writeFile(target, '{}')
  await assert.rejects(store.load(), TypeError)
} finally {
  await rm(folder, { force: true, recursive: true })
}
console.log('Passed')
```

## Source

Adapted from [OmniView · app/electron/main.cjs line 27](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/electron/main.cjs#L27) by Rashen Anupama (4Raisan). Inventory T118 · [MIT license](../../LICENSE).
