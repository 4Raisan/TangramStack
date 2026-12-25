function validEntry(entry) {
  return typeof entry?.id === 'string' && entry.id.length > 0 &&
    typeof entry.name === 'string' && entry.name.length > 0
}

export function recentDocuments(storage, { key = 'recent-documents-v1', limit = 25 } = {}) {
  if (!Number.isSafeInteger(limit) || limit < 1) throw new RangeError('Expected a positive limit')

  function list() {
    const raw = storage.getItem(key)
    if (raw === null) return []
    let entries
    try {
      entries = JSON.parse(raw)
    } catch {
      return []
    }
    if (!Array.isArray(entries)) return []
    const unique = new Map()
    for (const entry of entries) {
      if (validEntry(entry) && !unique.has(entry.id)) {
        const { id, name, openedAt } = entry
        unique.set(id, { id, name, openedAt: Number.isFinite(openedAt) ? openedAt : null })
        if (unique.size === limit) break
      }
    }
    return [...unique.values()]
  }

  function remember(entry) {
    if (!validEntry(entry)) throw new TypeError('Expected a document ID and name')
    const { id, name } = entry
    const entries = [{ id, name, openedAt: Date.now() }, ...list().filter(item => item.id !== id)]
    storage.setItem(key, JSON.stringify(entries.slice(0, limit)))
  }

  return { list, remember, clear: () => storage.removeItem(key) }
}
