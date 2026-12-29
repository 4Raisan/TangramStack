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
