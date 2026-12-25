import assert from 'node:assert/strict'
import * as api from './draft_retention.mjs'

import { mkdtemp, readdir, rm, utimes, writeFile } from 'node:fs/promises'
import { join } from 'node:path'
import { tmpdir } from 'node:os'

const directory = await mkdtemp(join(tmpdir(), 'draft-check-'))
const name = (id, suffix = '') => id.repeat(32) + '.json' + suffix
const now = Date.now()
const entries = [[name('a'), 1000], [name('b'), 5000], [name('c'), 60_000],
                 [name('d', '.tmp'), 60_000], [name('e', '.tmp'), 1000], ['notes.json', 60_000]]
try {
  for (const [filename, age] of entries) {
    const path = join(directory, filename)
    await writeFile(path, '{}')
    await utimes(path, new Date(now - age), new Date(now - age))
  }
  assert.deepEqual((await api.pruneDrafts(directory, {
    now, maxDrafts: 1, draftAgeMs: 30_000, tempAgeMs: 30_000,
  })).sort(), [name('b'), name('c'), name('d', '.tmp')])
  assert.deepEqual((await readdir(directory)).sort(), [name('a'), name('e', '.tmp'), 'notes.json'])
  assert.deepEqual(await api.pruneDrafts(join(directory, 'missing')), [])
} finally {
  await rm(directory, { force: true, recursive: true })
}
console.log('Passed')
