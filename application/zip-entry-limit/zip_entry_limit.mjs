export async function readZipEntry(declaredBytes, maxBytes, openChunks) {
  if (![declaredBytes, maxBytes].every(Number.isSafeInteger) ||
      declaredBytes < 0 || maxBytes < 0 || declaredBytes > maxBytes) {
    throw new RangeError('Invalid entry size or size exceeds preview budget')
  }
  const result = new Uint8Array(declaredBytes)
  let used = 0
  for await (const chunk of await openChunks()) {
    if (!(chunk instanceof Uint8Array)) throw new TypeError('Expected expanded bytes')
    if (chunk.byteLength > declaredBytes - used) {
      throw new RangeError('Entry expanded beyond its declared size')
    }
    result.set(chunk, used)
    used += chunk.byteLength
  }
  if (used !== declaredBytes) throw new RangeError('Entry ended before its declared size')
  return result
}
