import { spawnSync } from 'node:child_process'
import { createRequire } from 'node:module'
import { resolve } from 'node:path'

export function deploy(root = process.cwd(), run = spawnSync, cli) {
  const cwd = resolve(root)
  const local = createRequire(resolve(cwd, 'package.json'))
  const entry = cli ?? local.resolve('prisma')
  const result = run(process.execPath, [entry, 'migrate', 'deploy'], { cwd, stdio: 'inherit' })
  if (result.error) throw result.error
  if (result.status !== 0) throw Error('Prisma migration failed')
  return result.status
}
