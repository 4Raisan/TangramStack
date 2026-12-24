export async function request(url, parse, options = {}, send = fetch) {
  const headers = new Headers(options.headers)
  if (options.body instanceof FormData) headers.delete('Content-Type')
  else if (typeof options.body === 'string' && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json')
  }
  const response = await send(url, { ...options, headers })
  if (!response.ok) {
    const details = await response.json().catch(() => null)
    const message = typeof details?.error === 'string' ? details.error : 'HTTP ' + response.status
    throw Object.assign(Error(message), { status: response.status })
  }
  return parse(await response.json())
}
