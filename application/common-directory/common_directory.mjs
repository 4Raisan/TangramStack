export function commonDirectory(paths) {
  if (paths.length < 2) return ''
  const parents = paths.map(path => {
    const normalized = path.replaceAll('\\', '/')
    const segments = normalized.split('/')
    if (/^(?:\/|[A-Za-z]:)/.test(normalized) ||
        segments.some(segment => !segment || segment === '.' || segment === '..')) {
      throw new RangeError('Expected normalized relative file paths')
    }
    return segments.slice(0, -1)
  })
  const first = parents[0]
  let length = 0
  while (length < first.length && parents.every(parent => parent[length] === first[length])) {
    length++
  }
  return length ? first.slice(0, length).join('/') + '/' : ''
}
