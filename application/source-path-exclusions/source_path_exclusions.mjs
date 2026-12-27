const directories = [
  '.git', '.hg', '.svn', 'node_modules', 'vendor', 'dist', 'build', 'out',
  'coverage', '.next', '.nuxt', '.svelte-kit', '.turbo', '.cache', '.parcel-cache',
  '.pytest_cache', '__pycache__', '.venv', 'venv', 'target', 'bin', 'obj', '.idea', '.vscode'
]

const ignoredNames = new Set([
  'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', '.ds_store', 'thumbs.db'
])

export function sourcePathFilter(extraDirectories = []) {
  const excluded = new Set([...directories, ...extraDirectories].map(name => name.toLowerCase()))
  return function shouldIgnore(path) {
    const parts = path.replace(/\\/g, '/').toLowerCase().split('/').filter(part => part && part !== '.')
    const name = parts.at(-1) ?? ''
    return !name || parts.some(part => part === '..' || excluded.has(part)) ||
      name === '.env' || name.startsWith('.env.') ||
      /\.(?:min\.js|map)$/.test(name) || ignoredNames.has(name)
  }
}
