const extensions = ['ts', 'tsx', 'js', 'jsx', 'mjs', 'cjs', 'json']

function projectPath(...parts) {
  const output = []
  for (const part of parts.join('/').split('/')) {
    if (!part || part === '.') continue
    if (part === '..') {
      if (!output.length) return null
      output.pop()
    } else {
      output.push(part)
    }
  }
  return output.join('/')
}

function parent(path) {
  const end = path.lastIndexOf('/')
  return end < 0 ? '' : path.slice(0, end)
}

export function resolveRelativeImport(fromPath, specifier, files, { sourceRoot } = {}) {
  const clean = specifier.split(/[?#]/, 1)[0]
  const folder = parent(fromPath)
  let packageRoot = folder
  while (packageRoot && !files.has(packageRoot + '/package.json')) packageRoot = parent(packageRoot)
  let target
  if (clean.startsWith('@/') || clean.startsWith('~/')) {
    target = projectPath(sourceRoot ?? projectPath(packageRoot, 'src'), clean.slice(2))
  } else if (clean.startsWith('/')) {
    target = projectPath(packageRoot, clean.slice(1))
  } else if (/^\.\.?(?:\/|$)/.test(clean)) {
    target = projectPath(folder, clean)
  } else {
    return null
  }
  if (target === null) return null
  const candidates = target ? [target] : []
  const explicitExtension = /\.(ts|tsx|js|jsx|mjs|cjs)$/i.exec(target)
  if (explicitExtension) {
    candidates.push(...extensions.slice(0, 4).map(ext => target.slice(0, explicitExtension.index) + '.' + ext))
  } else if (!/\.[^/]+$/.test(target)) {
    if (target) candidates.push(...extensions.map(ext => target + '.' + ext))
    candidates.push(...extensions.map(ext => projectPath(target, 'index.' + ext)))
  }
  return candidates.find(candidate => files.has(candidate)) ?? null
}
