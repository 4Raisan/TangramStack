const verbs = 'get|post|put|patch|delete|options|head'
const js = [
  [new RegExp('\\b(?:app|router|server|fastify|api)\\s*\\.\\s*(' + verbs + '|all)\\s*\\(\\s*(["\'\\x60])([^"\'\\x60]+)\\2', 'gi'),
    match => [[match[1], match[3]]]],
]
const patterns = {
  JavaScript: js,
  TypeScript: js,
  Python: [
    [new RegExp('@(?:app|router|api|blueprint|bp)\\.(' + verbs + ')\\s*\\(\\s*(["\'])([^"\']+)\\2', 'g'),
      match => [[match[1], match[3]]]],
    [/@(?:app|router|api|blueprint|bp)\.route\s*\(\s*(["'])([^"']+)\1([^\n]*)/g, match => {
      const list = /\bmethods\s*=\s*\[([^\]]*)\]/.exec(match[3])
      const methods = list ? [...list[1].matchAll(/["']([A-Z]+)["']/g)].map(item => item[1]) : ['ANY']
      return methods.map(method => [method, match[2]])
    }],
  ],
  Java: [
    [/@(Get|Post|Put|Patch|Delete|Request)Mapping\s*\(\s*(?:value\s*=\s*)?"([^"]+)"/g,
      match => [[match[1] === 'Request' ? 'ANY' : match[1], match[2]]]],
  ],
  Go: [
    [/\b(Handle|HandleFunc|GET|POST|PUT|PATCH|DELETE)\s*\(\s*(["\x60])([^"\x60]+)\2/g,
      match => [[match[1].startsWith('Handle') ? 'ANY' : match[1], match[3]]]],
  ],
}
patterns.Kotlin = patterns.Java

export function extractRoutes(text, language, filePath) {
  const matches = []
  for (const [pattern, fields] of Object.hasOwn(patterns, language) ? patterns[language] : []) {
    for (const match of text.matchAll(pattern)) {
      for (const [verb, path] of fields(match)) {
        if (path.startsWith('/') && !path.includes('$' + '{')) {
          matches.push({ offset: match.index, path, method: verb.toUpperCase() === 'ALL' ? 'ANY' : verb.toUpperCase() })
        }
      }
    }
  }
  let line = 1
  let nextBreak = text.indexOf('\n')
  return matches.sort((left, right) => left.offset - right.offset).map(({ offset, ...route }) => {
    while (nextBreak >= 0 && nextBreak < offset) {
      line++
      nextBreak = text.indexOf('\n', nextBreak + 1)
    }
    return { ...route, filePath, line }
  })
}
