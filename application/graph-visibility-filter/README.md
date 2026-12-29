<h1><img src="assets/banner.svg" width="100%" alt="Graph Search and Visibility Filter"></h1>

Filter graph nodes by search text, category and focus.

![Graph records → View state → Node budget → Visible graph](assets/architecture.svg)

## Use in your project

Copy [graph_visibility_filter.mjs](graph_visibility_filter.mjs) into your project. Call `getVisibleGraph(document, viewState, limit)` with unique node and edge IDs after normalization. Redraw using the returned nodeIds and edgeIds sets. Empty kind, group and focus selections match all values. The selected node gets priority if it passes the filters. Search is a case-insensitive substring match. Isolation uses degree in the full graph, so an edge hidden by another filter still counts.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './graph_visibility_filter.mjs'

const document = {
  nodes: [
    { id: 'start', label: 'Start', group: 'code', kind: 'file' },
    { id: 'util', label: 'Utilities', group: 'code', kind: 'module', source: { path: 'shared/start.js' } },
    { id: 'note', label: 'Notes', group: 'docs', kind: 'documentation', metadata: { summary: 'Start here' } }
  ],
  edges: [{ id: 'link', source: 'start', target: 'util', kind: 'IMPORTS', inferred: true }]
}
assert.deepEqual(api.getVisibleGraph(document, { search: ' START ', activeGroups: ['code'] }), {
  nodeIds: new Set(['start', 'util']), edgeIds: new Set(['link'])
})
assert.deepEqual(api.getVisibleGraph(document, { showInferred: false }).edgeIds, new Set())
assert.deepEqual(api.getVisibleGraph(document, { search: 'start' }, 1).nodeIds, new Set(['start']))
assert.deepEqual(api.getVisibleGraph(document, { search: 'start', selectedId: 'note' }, 1).nodeIds, new Set(['note']))
assert.deepEqual(api.getVisibleGraph(document, { focusIds: new Set(['note']), isolationMode: 'isolated' }).nodeIds, new Set(['note']))
assert.deepEqual(api.getVisibleGraph(document, {}, 0).nodeIds, new Set())
console.log('Passed')
```

## Source

Adapted from [CodeWeb · app/graph-core.js line 450](https://github.com/4Raisan/CodeWeb/blob/7c740b837f4bf176f8862b48576072c0d080e9e3/app/graph-core.js#L450) by Rashen Anupama (4Raisan). Inventory T267 · [MIT license](../../LICENSE).
