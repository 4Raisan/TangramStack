import assert from 'node:assert/strict'
import * as api from './electron_sender.mjs'

const frame = { url: 'app://local/' }
const sender = { mainFrame: frame }
const wrapped = api.guard(() => ({ isDestroyed: () => false, webContents: sender }),
  url => url === 'app://local/', (_, id) => id)
assert.equal(wrapped({ sender, senderFrame: frame }, 4), 4)
assert.throws(() => wrapped({ sender: {}, senderFrame: frame }), /Untrusted/)
console.log('Passed')
