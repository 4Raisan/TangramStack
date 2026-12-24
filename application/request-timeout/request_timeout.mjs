export async function request(url, options = {}, timeout = 30000, send = fetch) {
  if (!Number.isInteger(timeout) || timeout < 1 || timeout > 2147483647) throw RangeError('Invalid timeout')
  const controller = new AbortController()
  const cancel = () => controller.abort(options.signal.reason)
  options.signal?.throwIfAborted()
  options.signal?.addEventListener('abort', cancel, { once: true })
  const timer = setTimeout(() => controller.abort(new Error('Request timed out')), timeout)
  try {
    return await send(url, { ...options, signal: controller.signal })
  } finally {
    clearTimeout(timer)
    options.signal?.removeEventListener('abort', cancel)
  }
}
