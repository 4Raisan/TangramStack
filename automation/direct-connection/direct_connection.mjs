export function directUrl(database, override) {
  const url = new URL(override || database)
  if (!['postgres:', 'postgresql:'].includes(url.protocol) || !url.hostname) throw Error('Expected PostgreSQL')
  if (!override && url.hostname.endsWith('.neon.tech')) {
    url.hostname = url.hostname.replace(/^([^.]+)-pooler\./, '$1.')
  }
  return url.href
}
