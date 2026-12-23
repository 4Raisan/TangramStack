export function cache(load, { ttl = 60000, capacity = 100, clock = Date.now } = {}) {
  if (!Number.isSafeInteger(capacity) || capacity < 1 || !Number.isFinite(ttl) || ttl < 0) {
    throw RangeError('Invalid cache limits')
  }
  const entries = new Map()
  return async (key, fresh = false) => {
    const hit = entries.get(key)
    if (!fresh && hit && clock() < hit.until) return hit.value
    const value = await load(key)
    entries.delete(key)
    if (entries.size >= capacity) entries.delete(entries.keys().next().value)
    entries.set(key, { value, until: clock() + ttl })
    return value
  }
}
