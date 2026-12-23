export function client(base, send = fetch) {
  const origin = new URL(base)
  if (origin.protocol !== 'https:') throw Error('HTTPS required')
  return async (path, { token, data, headers, method, signal } = {}) => {
    const url = new URL(path, origin)
    if (url.origin !== origin.origin) throw Error('Unexpected origin')
    const fields = new Headers(headers)
    if (token) fields.set('Authorization', 'Bearer ' + token)
    let body = data
    if (data instanceof FormData) fields.delete('Content-Type')
    else if (data !== undefined) {
      fields.set('Content-Type', 'application/json')
      body = JSON.stringify(data)
    }
    return send(url, { method: method ?? (data === undefined ? 'GET' : 'POST'),
      headers: fields, body, signal, redirect: 'error' })
  }
}
