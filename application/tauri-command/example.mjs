import assert from 'node:assert/strict'
import * as api from './tauri_command.mjs'

const label = api.command('label', value => {
  if (typeof value !== 'string') throw new TypeError('Expected a label')
  return value
}, async () => ({ invoke: async (name, args) => args[name] }))
assert.equal(await label({ label: 'Ready' }), 'Ready')
await assert.rejects(label({ label: 2 }), TypeError)
console.log('Passed')
