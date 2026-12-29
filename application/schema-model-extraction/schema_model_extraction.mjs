const decoratedLanguages = new Set(['Java', 'Kotlin', 'C#', 'Python', 'TypeScript', 'JavaScript'])

export function extractModels(text, language, filePath) {
  const patterns = []
  if (language === 'Prisma') patterns.push(/^[\t ]*(model|enum)[\t ]+([A-Za-z_]\w*)\b/gm)
  if (language === 'SQL') {
    patterns.push(/(CREATE\s+TABLE)\s+(?:IF\s+NOT\s+EXISTS\s+)?["`\[]?([A-Za-z_][\w.-]*)/gi)
  }
  if (decoratedLanguages.has(language)) {
    patterns.push(/(@(?:Entity|Table|Model))\b(?:[\t ]*\([^)]*\))?\s+(?:export[\t ]+)?(?:class|interface|type)[\t ]+([A-Za-z_]\w*)/g)
  }

  const models = []
  const seen = new Set()
  for (const pattern of patterns) {
    let line = 1
    let offset = 0
    for (const match of text.matchAll(pattern)) {
      while (offset < match.index) {
        if (text[offset] === '\n') line++
        offset++
      }
      const kind = match[1] === 'enum' ? 'enum' : 'model'
      const label = match[2]
      const id = `schema:${kind}:${label}:${filePath}`
      if (seen.has(id)) continue
      seen.add(id)
      models.push({ id, kind, label, group: 'data', line })
    }
  }
  return models
}
