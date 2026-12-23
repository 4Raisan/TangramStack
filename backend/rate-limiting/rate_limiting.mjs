export function limiter({ max, windowMs, capacity = 10000, increment, clock = Date.now }) {
  for (const n of [max, windowMs, capacity]) {
    if (!Number.isSafeInteger(n) || n < 1) throw new RangeError('Invalid limit')
  }
  const hits = new Map()
  function local(key) {
    const now = clock()
    for (const [id, entry] of hits) {
      if (entry.end > now) break
      hits.delete(id)
    }
    if (!hits.has(key)) {
      if (hits.size >= capacity) throw new Error('Counter capacity reached')
      hits.set(key, { count: 0, end: now + windowMs })
    }
    return ++hits.get(key).count
  }
  return async key => {
    try {
      const count = await (increment ?? local)(key, windowMs)
      if (!Number.isSafeInteger(count) || count < 1) return 503
      return count > max ? 429 : 200
    } catch {
      return 503
    }
  }
}
