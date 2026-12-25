import assert from 'node:assert/strict'
import * as api from './text_encoding_probe.mjs'

const bytes = (...values) => Uint8Array.from(values)
assert.equal(api.textEncoding(bytes(0xff, 0xfe, 0x41, 0)), 'utf-16le')
assert.equal(api.textEncoding(bytes(0xfe, 0xff, 0, 0x41)), 'utf-16be')
assert.equal(api.textEncoding(bytes(0xff, 0xfe, 0, 0, 65, 0, 0, 0)), null)
assert.equal(api.textEncoding(bytes(0xff, 0xfe, 0x41)), null)
assert.equal(api.textEncoding(bytes(0x41, 0, 0x42)), null)
assert.equal(api.textEncoding(bytes(0x90)), null)
assert.equal(api.textEncoding(new TextEncoder().encode('alpha β')), 'utf-8')
assert.equal(api.textEncoding(bytes(65, 0xe2, 0x82)), null)
assert.equal(api.textEncoding(bytes(65, 0xe2, 0x82), { partial: true }), 'utf-8')
console.log('Passed')
