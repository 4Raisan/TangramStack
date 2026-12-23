function parts(path) {
  return path.split(/[?#]/)[0].replace(/\/+$/, '').split('/')
}

export function matches(template, request) {
  const route = parts(template)
  const actual = parts(request)
  return route.length === actual.length && route.every((piece, i) => {
    if (/^(?::\w+|\[\w+\])$/.test(piece)) return actual[i].length > 0
    return piece === actual[i]
  })
}
