<h1><img src="assets/banner.svg" width="100%" alt="Desktop Support Links"></h1>

Open fixed project and discussion URLs through the Electron main process from a renderer action.

![Page → Main → Link → Shell](assets/architecture.svg)

## Use in your project

Copy [desktop_support_links.mjs](desktop_support_links.mjs) into your project. In Electron main, pass `registerSupportLinks` your sender-checking handler registrar and `url => shell.openExternal(url)`. Supply fixed destinations from trusted application configuration. Map the two channels to named preload methods; renderer arguments are ignored. Registration fails for an invalid destination before either handler is installed. The example records shell calls without opening a browser.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './desktop_support_links.mjs'

const handlers = new Map()
const opened = []
const register = (name, handler) => handlers.set(name, handler)
const open = async url => opened.push(url)
const links = { project: 'https://example.com/project', discussions: 'https://example.com/forum' }
assert.throws(() => api.registerSupportLinks(register, open, { ...links, discussions: 'file:///notes' }))
assert.equal(handlers.size, 0)
api.registerSupportLinks(register, open, links)
await handlers.get('support-project')({}, 'https://elsewhere.test/')
await handlers.get('open-discussions')({})
assert.deepEqual(opened, [links.project, links.discussions])
console.log('Passed')
```

## Source

Adapted from [OmniView · app/electron/main.cjs line 382](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/electron/main.cjs#L382) by Rashen Anupama (4Raisan). Inventory T117 · [MIT license](../../LICENSE).
