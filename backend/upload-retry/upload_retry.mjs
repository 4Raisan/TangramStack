export function retry(records, request) {
  if (!request.requestId) throw new TypeError('Missing request ID')
  const prior = records.find(row => row.requestId === request.requestId)
  if (!prior) return null
  const fields = ['name', 'type', 'size', 'sha256']
  if (prior.text !== request.text || fields.some(key =>
    request.file?.[key] == null || request.file[key] !== prior.file?.[key])) {
    throw Object.assign(new Error('Request ID already used'), { status: 409 })
  }
  return prior
}
