import assert from 'node:assert/strict'
import * as api from './desktop_preload.mjs'

import { EventEmitter } from 'node:events'

const ipc = new EventEmitter()
ipc.invoke = async (...args) => args
let bridge
api.exposeDesktop({ exposeInMainWorld(name, exposed) {
  assert.equal(name, 'desktop')
  bridge = exposed
}}, ipc)
assert.deepEqual(Object.keys(bridge), ['getVersion', 'checkUpdates', 'onUpdateStatus'])
assert.deepEqual(await bridge.getVersion(), ['get-version'])
assert.deepEqual(await bridge.checkUpdates('extra-channel'), ['check-updates', false])
assert.deepEqual(await bridge.checkUpdates(true), ['check-updates', true])
const payloads = []
const unsubscribe = bridge.onUpdateStatus((...args) => payloads.push(args))
ipc.emit('update-status', { sender: ipc }, { ready: true })
unsubscribe()
ipc.emit('update-status', {}, {})
assert.deepEqual(payloads, [[{ ready: true }]])
console.log('Passed')
