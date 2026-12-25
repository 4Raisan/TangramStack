export async function cleanup(provider, rooms) {
  const groups = new Map(Array.from(rooms, room => [room, []]))
  if (!groups.size) return []
  if (provider.nativeCleanup) return provider.nativeCleanup([...groups.keys()])
  for await (const item of provider.scan()) {
    groups.get(item.room)?.push(item)
  }
  const results = []
  for (const [room, items] of groups) {
    results.push(await provider.sweep(room, items))
  }
  return results
}
