export async function ownedRepo(id, userId, send = fetch) {
  if (![id, userId].every(v => typeof v === 'string' && /^[1-9][0-9]*$/.test(v))) {
    throw TypeError('Expected positive IDs')
  }
  const response = await send('https://api.github.com/repositories/' + id, { cache: 'no-store' })
  if (!response.ok) throw Error('GitHub lookup failed')
  const repo = await response.json()
  if (repo.private !== false || String(repo.id) !== id || String(repo.owner?.id) !== userId) {
    throw Error('Ownership check failed')
  }
  return repo
}
