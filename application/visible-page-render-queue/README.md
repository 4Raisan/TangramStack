<h1><img src="assets/banner.svg" width="100%" alt="Visible Page Render Queue"></h1>

Prioritize PDF pages near the viewport and drain pending work asynchronously.

![Scroll → Priority → Render → Publish](assets/architecture.svg)

## Use in your project

Copy [visible_page_render_queue.mjs](visible_page_render_queue.mjs) into your project. Create a queue with `pageRenderQueue(render, publish)`, where `render(page)` resolves to detached output and `publish(page, output)` applies it synchronously. Call `update(pages, top, height, margin)` on scroll. Supply unique page IDs and measure page bounds and `top` in the same scroll-content coordinate system. Handle the returned promise for render failures. Updates replace pending priorities and discard stale output. Call `reset()` before rescaling, replacing a document or disposing the queue. Call `forget(id)` after evicting a previously published page. In-flight work runs to completion, so keep the render itself bounded.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './visible_page_render_queue.mjs'

const pages = [
  { id: 1, top: 0, bottom: 100 }, { id: 2, top: 100, bottom: 200 },
  { id: 3, top: 200, bottom: 300 }, { id: 4, top: 300, bottom: 400 },
]
const started = []
const published = []
let release
const gate = new Promise(resolve => { release = resolve })
const queue = api.pageRenderQueue(async page => {
  started.push(page.id)
  if (page.id === 2) await gate
  if (page.id === 1) throw new Error('unavailable')
  return `page-${page.id}`
}, (page, result) => published.push([page.id, result]))
const first = queue.update(pages, 120, 50, 100)
await Promise.resolve()
assert.deepEqual(started, [2])
const next = queue.update(pages, 320, 50, 0)
release()
await Promise.all([first, next])
assert.deepEqual(started, [2, 4])
assert.deepEqual(published, [[4, 'page-4']])
await queue.update(pages, 320, 50, 0)
assert.deepEqual(started, [2, 4])
queue.reset()
await assert.rejects(queue.update(pages, 0, 200, 0), AggregateError)
assert.deepEqual(published.at(-1), [2, 'page-2'])

const replacements = []
let finishOldRender
const replacementQueue = api.pageRenderQueue(page => page.content, (_, output) => replacements.push(output))
const previous = replacementQueue.update([
  { ...pages[0], content: new Promise(resolve => { finishOldRender = resolve }) },
], 0, 100, 0)
await Promise.resolve()
replacementQueue.reset()
const replacement = replacementQueue.update([{ ...pages[0], content: 'new layout' }], 0, 100, 0)
finishOldRender('old layout')
await Promise.all([previous, replacement])
assert.deepEqual(replacements, ['new layout'])
console.log('Passed')
```

## Source

Adapted from [OmniView · app/src/viewers/pdfViewer.js line 330](https://github.com/4Raisan/OmniView/blob/a0e9ffa1bd5d3e39006c443087af706be75957e4/app/src/viewers/pdfViewer.js#L330) by Rashen Anupama (4Raisan). Inventory T125 · [MIT license](../../LICENSE).
