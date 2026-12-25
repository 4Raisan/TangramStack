import { mkdtemp, mkdir, readFile, rename, rm, writeFile } from 'node:fs/promises'
import { dirname, join, resolve } from 'node:path'

export function recentStore(filename) {
  const target = resolve(filename)
  const directory = dirname(target)
  let pending = Promise.resolve()

  async function save(entries) {
    if (!Array.isArray(entries)) throw new TypeError('Expected an array')
    const snapshot = JSON.stringify(entries)
    const write = pending.then(async () => {
      await mkdir(directory, { recursive: true })
      const temporary = await mkdtemp(join(directory, '.recent-'))
      const staged = join(temporary, 'history.json')
      try {
        await writeFile(staged, snapshot, { mode: 0o600 })
        await rename(staged, target)
      } finally {
        await rm(temporary, { force: true, recursive: true }).catch(() => {})
      }
    })
    pending = write.catch(() => {})
    return write
  }

  async function load() {
    let raw
    try {
      raw = await readFile(target, 'utf8')
    } catch (error) {
      if (error.code === 'ENOENT') return []
      throw error
    }
    const entries = JSON.parse(raw)
    if (!Array.isArray(entries)) throw new TypeError('Expected an array in history')
    return entries
  }

  return { load, save }
}
