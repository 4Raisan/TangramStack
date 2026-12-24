export async function cleanup(rows, remove, finish) {
  const failed = []
  for (const row of rows) {
    if (row.state !== 'claimed' || !row.key) continue
    try {
      await remove(row.key)
      if (!await finish(row.key)) throw Error('Claim changed')
    } catch (error) {
      failed.push({ key: row.key, error })
    }
  }
  return failed
}
