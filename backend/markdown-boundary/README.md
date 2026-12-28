<h1><img src="assets/banner.svg" width="100%" alt="Markdown Rendering Boundary"></h1>

Convert Markdown or accept authored HTML, then pass both formats through the same tag and attribute allowlist.

![Article → Markdown → Sanitizer → Output](assets/architecture.svg)

## Use in your project

Copy [markdown_boundary.mjs](markdown_boundary.mjs) into your project. Install npm packages marked@15 and sanitize-html@2 in the Node project. The same HTML allowlist applies to both inputs. Render the result in an HTML content container. Keep dependencies patched and set input size limits in your host.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './markdown_boundary.mjs'

assert.match(api.render('**Hello**', 'markdown'), /<strong>Hello<\/strong>/)
for (const format of ['html', 'markdown']) {
  const result = api.render('<p style="color:red">Hello</p>', format)
  assert.equal(result.trim(), '<p>Hello</p>')
}
assert.throws(() => api.render('hello', 'unknown'))
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/content.ts line 13](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/content.ts#L13) by Rashen Anupama (4Raisan). Inventory T246 · [MIT license](../../LICENSE).
