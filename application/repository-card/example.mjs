import assert from 'node:assert/strict'
import * as api from './repository_card.mjs'

const card = api.repositoryCard({ name: ' Demo ', description: null })
assert.equal(card.title, 'Demo')
assert.equal(card.summary, 'Explore Demo on GitHub.')
const long = api.repositoryCard({ name: 'Demo', description: 'a'.repeat(300) })
assert.equal(long.summary.length, 240)
assert.equal(long.description.length, 300)
assert.throws(() => api.repositoryCard({ name: ' ' }), TypeError)
console.log('Passed')
