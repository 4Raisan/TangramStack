export function sendJson(response, status, value) {
  const json = JSON.stringify(value)
  if (json === undefined) throw new TypeError('Expected JSON data')
  response.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff'
  })
  response.end(json)
}
