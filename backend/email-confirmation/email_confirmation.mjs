import { createHash } from 'node:crypto'

export async function confirm(token, transaction, now = Date.now()) {
  if (typeof token !== 'string' || !token) return false
  const digest = createHash('sha256').update(token).digest('hex')
  return transaction(async tx => {
    const row = await tx.claim(digest, now)
    if (!row) return false
    if (!await tx.confirmEmail(row.userId, row.email)) throw Error('Account changed')
    return true
  })
}
