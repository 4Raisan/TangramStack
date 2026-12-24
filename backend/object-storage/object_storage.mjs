export function storage(bucket, prefix) {
  function validate(value) {
    if (typeof value !== 'string' || !/^[\w./-]+$/.test(value) ||
        value.split('/').some(part => ['', '.', '..'].includes(part))) throw Error('Invalid key')
    return value
  }
  const base = validate(prefix) + '/'
  return {
    put: (key, bytes, contentType) => bucket.put(base + validate(key), bytes, { httpMetadata: { contentType } }),
    get: key => bucket.get(base + validate(key)),
    remove: key => bucket.delete(base + validate(key))
  }
}
