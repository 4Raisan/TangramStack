import { createHmac } from 'node:crypto'
import { isIPv4 } from 'node:net'

export function keys(secret, address, account) {
  if (!Buffer.isBuffer(secret) || secret.length < 32) throw Error('Missing key material')
  const key = (kind, value) => kind + ':' + createHmac('sha256', secret)
    .update(kind + ':' + value).digest('hex')
  let ip = address?.trim().toLowerCase() || 'unknown'
  if (ip.startsWith('::ffff:') && isIPv4(ip.slice(7))) ip = ip.slice(7)
  const result = [key('ip', ip)]
  if (account != null && String(account).trim()) result.push(key('account', String(account).trim()))
  return result
}
