export async function limitedBody(request, limit) {
  if (!Number.isSafeInteger(limit) || limit < 1) throw RangeError('Invalid limit')
  const overflow = () => Object.assign(Error('Body too large'), { status: 413 })
  if (Number(request.headers.get('content-length')) > limit) throw overflow()
  if (!request.body) return new Uint8Array()
  const reader = request.body.getReader()
  const chunks = []
  let total = 0
  try {
    while (true) {
      const { done, value } = await reader.read()
      if (done) break
      total += value.byteLength
      if (total > limit) {
        await reader.cancel().catch(() => {})
        throw overflow()
      }
      chunks.push(value)
    }
  } finally {
    reader.releaseLock()
  }
  const bytes = new Uint8Array(total)
  let offset = 0
  for (const chunk of chunks) {
    bytes.set(chunk, offset)
    offset += chunk.byteLength
  }
  return bytes
}
