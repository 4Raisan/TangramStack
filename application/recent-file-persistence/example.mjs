import assert from 'node:assert/strict'
import * as api from './recent_file_persistence.mjs'

import { mkdtemp, mkdir, readdir, rm, writeFile } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const folder = await mkdtemp(join(tmpdir(), 'recent-check-'))
try {
  const target = join(folder, 'history.json')
  const store = api.recentStore(target)
  assert.deepEqual(await store.load(), [])
  await mkdir(target)
  await assert.rejects(store.save([{ id: 'blocked' }]))
  await rm(target, { recursive: true })
  await Promise.all([store.save([{ id: 'a' }]), store.save([{ id: 'b' }])])
  assert.deepEqual(await api.recentStore(target).load(), [{ id: 'b' }])
  assert.deepEqual(await readdir(folder), ['history.json'])
  await writeFile(target, '{}')
  await assert.rejects(store.load(), TypeError)
} finally {
  await rm(folder, { force: true, recursive: true })
}
console.log('Passed')
