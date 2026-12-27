function callArguments(text, opening) {
  let quote
  let depth = 0
  for (let index = opening; index < text.length; index++) {
    const char = text[index]
    if (quote) {
      if (char === '\\') index++
      else if (char === quote) quote = undefined
    } else if (char === '"' || char === "'" || char === '\x60') {
      quote = char
    } else if (char === '(') {
      depth++
    } else if (char === ')' && --depth === 0) {
      return text.slice(opening + 1, index)
    }
  }
  return ''
}

export function findFrontendCalls(text) {
  const calls = []
  let line = 1
  let nextBreak = text.indexOf('\n')
  const pattern = /\b(fetch|apiRequest|axios(?:\.(get|post|put|patch|delete|head|options))?)\s*\(\s*(["'\x60])((?:\\.|(?!\3)[^\\\r\n])*)\3\s*(?=[,)])/g
  for (const match of text.matchAll(pattern)) {
    const path = match[4].split(/[?#]/, 1)[0]
    if (!path.startsWith('/') || path.startsWith('//') || /\\|\$\{/.test(path)) continue
    const opening = text.indexOf('(', match.index)
    const args = callArguments(text, opening)
    const options = args.slice(match[0].length - (opening - match.index + 1))
    const literal = /\bmethod\s*:\s*["'](GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS)["']/i.exec(options)
    const defaultMethod = match[1] === 'fetch' && !/\bmethod\s*:/.test(options) ? 'GET' : 'ANY'
    const method = match[2]?.toUpperCase() ?? literal?.[1].toUpperCase() ?? defaultMethod
    while (nextBreak >= 0 && nextBreak < match.index) {
      line++
      nextBreak = text.indexOf('\n', nextBreak + 1)
    }
    calls.push({ path, method, line, offset: match.index })
  }
  return calls
}
