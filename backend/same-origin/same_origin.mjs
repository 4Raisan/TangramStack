export function sameOrigin(request) {
  const target = new URL(request.url)
  return ['https:', 'http:'].includes(target.protocol) &&
    request.headers.get('Origin') === target.origin
}
