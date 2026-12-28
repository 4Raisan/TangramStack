<h1><img src="assets/banner.svg" width="100%" alt="Marked HTML Section Update"></h1>

Replace only the region between known markers and fail if they are missing.

![HTML → Markers → Content → Output](assets/architecture.svg)

## Use in your project

Copy [marked_section.mjs](marked_section.mjs) into your project. Choose unique marker comments. Pass trusted, already escaped markup. Check the result before writing. Missing, reversed and duplicate markers raise errors.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './marked_section.mjs'

const template = 'A<!-- generated:start -->old<!-- generated:end -->Z'
const html = api.replaceSection(template, '<p>$1</p>')
assert.equal(html, 'A<!-- generated:start -->\n<p>$1</p>\n<!-- generated:end -->Z')
assert.throws(() => api.replaceSection(template + template, 'x'))
assert.throws(() => api.replaceSection('', 'x'))
console.log('Passed')
```

## Source

Adapted from Portfolio (private project) by Rashen Anupama (4Raisan). Inventory T207 · [MIT license](../../LICENSE).
