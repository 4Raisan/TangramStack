import { randomBytes, createHash } from 'node:crypto'

export async function issue({ page, userId, email, save, send, ttlMs = 900000 }) {
  const url = new URL(page)
  if (url.protocol !== 'https:' || !Number.isSafeInteger(ttlMs) || ttlMs <= 0) {
    throw Error('Invalid delivery settings')
  }
  const token = randomBytes(32).toString('hex')
  const digest = createHash('sha256').update(token).digest('hex')
  const expires = Date.now() + ttlMs
  await save({ userId, email, digest, expires })
  url.searchParams.set('token', token)
  await send(email, url.href)
  return expires
}
