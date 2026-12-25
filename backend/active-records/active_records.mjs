export async function active(store, lifetime, now = Date.now()) {
  if (!Number.isFinite(lifetime) || lifetime <= 0 || !Number.isFinite(now)) {
    throw new RangeError('Invalid lifetime or clock')
  }
  const rows = (await store.list()).map(row => {
    if (!row.id || row.version == null || !Number.isFinite(row.createdAt) ||
        !Number.isFinite(row.expiresAt)) throw new TypeError('Invalid stored record')
    return { ...row, expiresAt: Math.min(row.expiresAt, row.createdAt + lifetime) }
  })
  for (const row of rows) {
    if (row.expiresAt <= now) await store.removeIfCurrent(row.id, row.version)
  }
  return rows.filter(row => row.expiresAt > now).sort((a, b) => b.createdAt - a.createdAt)
}
