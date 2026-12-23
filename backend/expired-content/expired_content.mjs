export async function archive(rows, archiveIfCurrent, now = Date.now(), grace = 72 * 3600000) {
  if (!Number.isFinite(grace) || grace < 0 || !Number.isFinite(now)) throw RangeError('Invalid time')
  let count = 0
  for (const row of rows) {
    if (!['published', 'scheduled'].includes(row.status) || row.version == null || row.id == null) continue
    if (!Number.isFinite(row.start) || !Number.isFinite(row.end)) continue
    if (row.start <= now && row.end <= now - grace &&
        await archiveIfCurrent(row.id, row.version, row.status)) count++
  }
  return count
}
