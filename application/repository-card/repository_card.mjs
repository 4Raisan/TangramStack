function clip(text, limit) {
  return Array.from(text).slice(0, limit).join('')
}

export function repositoryCard(repo) {
  const name = repo.name?.trim()
  if (!name) throw new TypeError('Repository name required')
  const title = clip(name, 120)
  const text = repo.description?.trim() || 'Explore ' + title + ' on GitHub.'
  return {
    title,
    summary: clip(text, 240),
    description: clip(text, 10000),
    tags: clip(repo.language?.trim() || '', 200)
  }
}
