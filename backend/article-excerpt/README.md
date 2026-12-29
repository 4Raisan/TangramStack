<h1><img src="assets/banner.svg" width="100%" alt="HTML and Markdown Excerpts"></h1>

Generate a plain-text preview from rendered article content.

![Article → Renderer → Text → Excerpt](assets/architecture.svg)

## Use in your project

Copy [article_excerpt.mjs](article_excerpt.mjs) into your project. Install marked@15 and sanitize-html@2 with npm. Set a request size limit upstream. The result is plain text. Use textContent when displaying it because decoded entities can contain angle brackets.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './article_excerpt.mjs'

assert.equal(api.excerpt('**Tea** & coffee', 'markdown'), 'Tea & coffee')
assert.equal(api.excerpt('<p>One &amp; two</p>', 'html'), 'One & two')
assert.equal(api.excerpt('Hello', 'html', 3), 'Hel')
assert.equal(api.excerpt('<p>One</p><p>Two</p>', 'html'), 'One Two')
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/lib/content.ts line 38](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/content.ts#L38) by Rashen Anupama (4Raisan). Inventory T256 · [MIT license](../../LICENSE).
