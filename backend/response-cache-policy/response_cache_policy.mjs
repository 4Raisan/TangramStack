export function cachePolicy({ shared = false, status = 200, method = 'GET', seconds = 60 } = {}) {
  if (shared !== true || status !== 200 || !['GET', 'HEAD'].includes(method)) {
    return 'private, no-store'
  }
  if (!Number.isSafeInteger(seconds) || seconds < 0) throw new RangeError('Invalid cache lifetime')
  return 'public, max-age=' + seconds
}
