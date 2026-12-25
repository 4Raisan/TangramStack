import { createHash } from 'node:crypto'

export async function allocate(key, insert, attempts = 10000) {
  if (!Number.isInteger(attempts) || attempts < 1 || attempts > 10000) {
    throw new RangeError('Invalid probe limit')
  }
  const seed = createHash('sha256').update(key).digest().readUInt32BE(0)
  for (let i = 0; i < attempts; i++) {
    const id = String((seed + i) % 10000).padStart(4, '0')
    if (await insert(id)) return id
  }
  throw new Error('Public ID probe limit reached')
}
