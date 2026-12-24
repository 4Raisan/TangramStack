export function redact(value, sensitive = /token|secret|signature|password|email|phone|card|address|account|authorization|cookie/i) {
  function walk(item, depth) {
    if (depth > 12) return '[depth limit]'
    if (Array.isArray(item)) return item.map(child => walk(child, depth + 1))
    if (item === null || typeof item !== 'object') return item
    return Object.fromEntries(Object.entries(item).map(([key, child]) => {
      sensitive.lastIndex = 0
      return [key, sensitive.test(key) ? '[redacted]' : walk(child, depth + 1)]
    }))
  }
  return walk(value, 0)
}
