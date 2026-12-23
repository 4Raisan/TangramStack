export function footer(repo) {
  if (!/^[\w-]+\/[\w.-]+$/.test(repo) || ['.', '..'].includes(repo.split('/')[1])) {
    throw TypeError('Expected owner/repository')
  }
  const url = 'https://github.com/' + repo
  return [
    { label: 'Star on GitHub', url },
    { label: 'Latest release', url: url + '/releases/latest' }
  ]
}
