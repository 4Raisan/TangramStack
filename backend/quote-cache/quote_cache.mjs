export function quotes(load, ttl, now = Date.now) {
  if (!Number.isFinite(ttl) || ttl < 0) throw RangeError('Invalid TTL')
  let quote, pending
  return async () => {
    const age = quote && now() - quote.time
    if (quote && age >= 0 && age < ttl) return quote
    if (!pending) {
      pending = Promise.resolve().then(load).then(rate => {
        if (!Number.isFinite(rate) || rate <= 0) throw Error('Invalid quote')
        quote = Object.freeze({ rate, time: now() })
        return quote
      }).finally(() => { pending = undefined })
    }
    return pending
  }
}
