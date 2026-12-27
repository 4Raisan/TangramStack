import assert from 'node:assert/strict'
import * as api from './graph_fingerprint.mjs'

const document = {
  nodes: [{ id: 'a', kind: 'file', label: 'A' }, { id: 'b', kind: 'file' }],
  edges: [{ source: 'a', target: 'b', kind: 'IMPORTS', id: 'edge' }],
}
const key = api.fingerprintDocument(document)
assert.match(key, /^kg-[0-9a-f]{8}$/)
const edited = structuredClone(document)
edited.nodes[0].label = 'Renamed'
assert.equal(api.fingerprintDocument(edited), key)
edited.edges[0].target = 'a'
assert.notEqual(api.fingerprintDocument(edited), key)
assert.notEqual(api.fingerprintDocument({ ...document, nodes: [...document.nodes].reverse() }), key)
console.log('Passed')
