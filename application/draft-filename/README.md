<h1><img src="assets/banner.svg" width="100%" alt="File-Specific Draft Key"></h1>

Derive a stable draft filename from the normalized document path instead of embedding that path in the name.

![Document → Path → Digest → Draft](assets/architecture.svg)

## Use in your project

Copy [draft_filename.mjs](draft_filename.mjs) into your project. Call `draftFilename` with the absolute path selected by your host and join the returned basename to a dedicated draft directory. Select the path flavor explicitly when processing paths from another host. Windows paths are case-folded. Symlinks and hard links can still produce different keys, and case-sensitive Windows folders may need their own path policy. Store drafts in private app data; the filename is a lookup key.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './draft_filename.mjs'

const key = api.draftFilename('C:\\Reports\\draft.txt', true)
assert.match(key, /^[a-f0-9]{32}\.json$/)
assert.equal(api.draftFilename('c:/reports/folder/../Draft.txt', true), key)
assert.match(api.draftFilename('\\\\server\\share\\draft.txt', true), /^[a-f0-9]{32}\.json$/)
assert.notEqual(api.draftFilename('/Docs/a', false), api.draftFilename('/docs/a', false))
assert.throws(() => api.draftFilename('C:draft.txt', true), TypeError)
assert.throws(() => api.draftFilename('\\draft.txt', true), TypeError)
console.log('Passed')
```

## Source

Adapted from [OmniView · app/electron/main.cjs line 43](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/electron/main.cjs#L43) by Rashen Anupama (4Raisan). Inventory T119 · [MIT license](../../LICENSE).
