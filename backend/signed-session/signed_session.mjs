import { webcrypto, randomUUID } from 'node:crypto'

const encode = text => new TextEncoder().encode(text)

function signingKey(secret) {
  if (!(secret instanceof Uint8Array) || secret.length < 32) throw Error('Invalid signing key')
  return webcrypto.subtle.importKey('raw', secret, { name: 'HMAC', hash: 'SHA-256' },
    false, ['sign', 'verify'])
}

export async function issue(secret, seconds = 3600, now = Date.now()) {
  if (!Number.isSafeInteger(seconds) || seconds <= 0) throw RangeError('Invalid lifetime')
  const id = randomUUID()
  const body = ['v1', Math.floor(now / 1000) + seconds, id].join('.')
  const mac = await webcrypto.subtle.sign('HMAC', await signingKey(secret), encode(body))
  const token = body + '.' + Buffer.from(mac).toString('base64url')
  const cookie = '__Host-session=' + token + '; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=' + seconds
  return { id, token, cookie }
}

export async function verify(token, secret, now = Date.now()) {
  if (typeof token !== 'string' || !/^v1\.\d{1,16}\.[a-f0-9-]{36}\.[\w-]{43}$/.test(token)) return null
  const [version, expiry, id, tag] = token.split('.')
  if (Number(expiry) <= Math.floor(now / 1000)) return null
  const bytes = Buffer.from(tag, 'base64url')
  if (bytes.toString('base64url') !== tag) return null
  const valid = await webcrypto.subtle.verify('HMAC', await signingKey(secret), bytes,
    encode([version, expiry, id].join('.')))
  return valid ? id : null
}
