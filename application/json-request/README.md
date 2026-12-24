<h1><img src="assets/banner.svg" width="100%" alt="Validated JSON Request"></h1>

Return typed JSON or turn an API error into an editor-facing message.

![Fetch options → HTTP response → Parse JSON → Editor](assets/architecture.svg)

## Use in your project

Copy [json_request.mjs](json_request.mjs) into your project. Pass a runtime schema parser that returns validated data or throws. Supply serialized JSON or FormData as body. Only show server messages intended for users. Successful empty responses need a separate adapter.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './json_request.mjs'

const parse = data => { if (typeof data.id !== 'number') throw Error('Bad ID'); return data.id }
assert.equal(await api.request('/item', parse, {}, () => Response.json({ id: 2 })), 2)
await assert.rejects(api.request('/item', parse, {}, () => new Response('', { status: 404 })), /404/)
console.log('Passed')
```

## Source

Adapted from [RaisanWall · src/scripts/studio.ts line 5](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/scripts/studio.ts#L5) by Rashen Anupama (4Raisan). Inventory T052 · [MIT license](../../LICENSE).
