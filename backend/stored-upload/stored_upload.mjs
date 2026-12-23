import { createHash } from 'node:crypto'

export async function verifyUpload(expected, open, limit) {
  if (!Number.isSafeInteger(limit) || !Number.isSafeInteger(expected.size) ||
      expected.size < 0 || expected.size > limit || !expected.key || !expected.type) return false
  const file = await open(expected.key)
  if (file.key !== expected.key || file.size !== expected.size || file.type !== expected.type) return false
  const hash = createHash('sha256')
  let size = 0
  for await (const chunk of file.body) {
    if (!(chunk instanceof Uint8Array)) throw TypeError('Expected bytes')
    size += chunk.byteLength
    if (size > expected.size) return false
    hash.update(chunk)
  }
  return size === expected.size && hash.digest('hex') === expected.sha256
}
