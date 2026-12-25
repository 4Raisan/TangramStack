import { lstat, readdir, unlink } from 'node:fs/promises'
import { join } from 'node:path'

const day = 24 * 60 * 60 * 1000

export async function pruneDrafts(directory, {
  now = Date.now(), maxDrafts = 20, draftAgeMs = 7 * day, tempAgeMs = day,
} = {}) {
  if (![now, maxDrafts, draftAgeMs, tempAgeMs].every(Number.isSafeInteger) ||
      Math.min(now, maxDrafts, draftAgeMs, tempAgeMs) < 0) {
    throw new RangeError('Expected nonnegative integer retention settings')
  }
  const ignoreMissing = error => {
    if (error.code !== 'ENOENT') throw error
  }
  const names = await readdir(directory).catch(ignoreMissing) ?? []
  const drafts = []
  const expired = []
  for (const name of names) {
    if (!/^[a-f0-9]{32}\.json(?:\.tmp)?$/.test(name)) continue
    const metadata = await lstat(join(directory, name)).catch(ignoreMissing)
    if (!metadata?.isFile()) continue
    const temporary = name.endsWith('.tmp')
    const maxAge = temporary ? tempAgeMs : draftAgeMs
    if (now - metadata.mtimeMs >= maxAge) expired.push(name)
    else if (!temporary) drafts.push({ name, modified: metadata.mtimeMs })
  }
  drafts.sort((a, b) => b.modified - a.modified || a.name.localeCompare(b.name))
  const removed = []
  for (const name of expired.concat(drafts.slice(maxDrafts).map(draft => draft.name))) {
    await unlink(join(directory, name)).then(() => removed.push(name), ignoreMissing)
  }
  return removed
}
