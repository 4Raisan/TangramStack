export function throttle(sweep, interval, clock = () => performance.now()) {
  if (!Number.isFinite(interval) || interval < 0) throw RangeError('Invalid interval')
  let last = -Infinity
  let busy = false
  return async () => {
    const now = clock()
    if (busy || now - last < interval) return []
    last = now
    busy = true
    try { return await sweep() }
    finally { busy = false }
  }
}
