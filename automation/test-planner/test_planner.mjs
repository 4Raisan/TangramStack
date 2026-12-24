export function plan(entries, folders, force = false) {
  if (force) return null
  const suites = new Set()
  for (const { path, status } of entries) {
    const file = path.replaceAll('\\', '/').replace(/^\.\//, '')
    if (status !== 'M') return null
    if (/\.(md|mdx|txt)$/i.test(file)) continue
    const rules = Object.entries(folders).filter(([dir]) => file.startsWith(dir + '/'))
    if (!rules.length) return null
    for (const [, name] of rules) suites.add(name)
  }
  return [...suites].sort()
}
