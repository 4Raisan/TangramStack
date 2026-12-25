import assert from 'node:assert/strict'
import * as api from './zip_entry_limit.mjs'

import { Readable } from 'node:stream'
import { createInflateRaw, deflateRawSync } from 'node:zlib'

const content = Buffer.from('viewer preview')
const compressed = deflateRawSync(content)
const open = () => Readable.from([compressed]).pipe(createInflateRaw())
const result = await api.readZipEntry(content.length, 32, open)
assert.deepEqual(Buffer.from(result), content)
await assert.rejects(api.readZipEntry(100, 32, () => assert.fail('Opened oversized entry')), RangeError)
await assert.rejects(api.readZipEntry(4, 32, open), /beyond its declared size/)
await assert.rejects(api.readZipEntry(20, 32, open), /ended before its declared size/)
assert.deepEqual(await api.readZipEntry(0, 0, () => []), new Uint8Array())
console.log('Passed')
