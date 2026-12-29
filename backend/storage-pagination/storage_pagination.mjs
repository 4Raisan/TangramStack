export async function* objects(list, prefix, maxPages = 1000) {
  if (!Number.isSafeInteger(maxPages) || maxPages < 1) throw new RangeError('Invalid page limit')
  let cursor
  const seen = new Set()
  for (let page = 0; page < maxPages; page++) {
    const result = await list({ prefix, cursor })
    if (!Array.isArray(result.blobs) || typeof result.hasMore !== 'boolean') {
      throw new TypeError('Invalid storage response')
    }
    if (result.hasMore) {
      cursor = result.cursor
      if (typeof cursor !== 'string' || !cursor || seen.has(cursor)) {
        throw new Error('Missing or repeated cursor')
      }
      seen.add(cursor)
    }
    yield* result.blobs
    if (!result.hasMore) return
  }
  throw new Error('Storage page limit exceeded')
}
