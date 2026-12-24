export async function claimUnused(key, snapshot, claimIfPending) {
  if (!key) throw Error('Missing object key')
  const { revision, referenced } = await snapshot()
  if (revision == null) throw Error('Missing revision')
  if (referenced.has(key)) return 'in-use'
  return await claimIfPending(key, revision) ? 'claimed' : 'retry'
}
