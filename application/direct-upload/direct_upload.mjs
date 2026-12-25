export async function upload(file, requestId, { reserve, transfer, confirm }, limit = 10_485_760) {
  if (!requestId || !Number.isSafeInteger(limit) || limit < 1 || file.size > limit) {
    throw new RangeError('Invalid request or file too large')
  }
  const bytes = await file.arrayBuffer()
  if (bytes.byteLength !== file.size) throw new Error('File size changed')
  const digest = await crypto.subtle.digest('SHA-256', bytes)
  const sha256 = Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2, '0')).join('')
  const ticket = await reserve({ requestId, name: file.name, type: file.type, size: file.size, sha256 })
  if (ticket.complete) return ticket
  await transfer(ticket, bytes)
  return confirm(ticket.id, requestId)
}
