const groups = ['dependencies', 'devDependencies', 'peerDependencies', 'optionalDependencies']

function isRecord(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
}

export function packageDependencies(text) {
  let manifest
  try {
    manifest = JSON.parse(text)
  } catch (error) {
    if (error instanceof SyntaxError) return []
    throw error
  }
  if (!isRecord(manifest)) return []
  const dependencies = []
  for (const group of groups) {
    if (!isRecord(manifest[group])) continue
    for (const [name, version] of Object.entries(manifest[group])) {
      if (typeof version === 'string') dependencies.push({ name, version, group })
    }
  }
  return dependencies
}
