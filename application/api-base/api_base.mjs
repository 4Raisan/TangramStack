export function apiBase(setting) {
  const raw = setting?.trim()
  if (!raw) return '/api'
  const url = new URL(raw)
  if (!['http:', 'https:'].includes(url.protocol) || url.username || url.password || url.search || url.hash) {
    throw TypeError('Invalid API base')
  }
  const path = url.pathname.replace(/\/+$/, '')
  return url.origin + (path.endsWith('/api') ? path : path + '/api')
}
