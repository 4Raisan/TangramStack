import { createHmac } from 'node:crypto'

export async function visit({ path, client, secret, exists, insert, now = Date.now() }) {
  if (!client || !Buffer.isBuffer(secret) || secret.length < 32) return false
  if (!await exists(path)) return false
  const day = Math.floor(now / 86400000)
  const digest = createHmac('sha256', secret)
    .update(JSON.stringify(['visit', day, path, client])).digest('hex')
  return insert(digest, day)
}
