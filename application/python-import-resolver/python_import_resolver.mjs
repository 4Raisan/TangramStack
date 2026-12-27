export function resolvePythonImport(fromPath, specifier, files, roots = ['src', '', 'lib']) {
  const match = /^(\.*)([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)?$/.exec(specifier)
  if (!match || !specifier) return null
  const [, dots, moduleName = ''] = match
  const modulePath = moduleName.replace(/\./g, '/')
  let bases = roots.map(root => [root, modulePath].filter(Boolean).join('/'))
  if (dots) {
    const directory = fromPath.split('/').slice(0, -1)
    for (let level = 0; level < dots.length; level++) {
      if (!directory.length || !files.has(directory.join('/') + '/__init__.py')) return null
      if (level + 1 < dots.length) directory.pop()
    }
    bases = [[...directory, modulePath].filter(Boolean).join('/')]
  }
  for (const base of bases) {
    if (!base) continue
    if (files.has(base + '/__init__.py')) return base + '/__init__.py'
    if (modulePath && files.has(base + '.py')) return base + '.py'
  }
  return null
}
