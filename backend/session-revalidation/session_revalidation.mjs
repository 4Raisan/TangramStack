export function refresher(clients) {
  let running
  async function refresh(client) {
    let session
    try { session = await client.validate() }
    catch { session = null }
    if (!clients.has(client)) return
    if (!session?.active || session.id == null || session.id !== client.userId) {
      clients.delete(client)
      await client.close()
      return
    }
    client.role = session.role
  }
  return () => {
    if (!running) {
      running = Promise.allSettled([...clients].map(refresh))
        .finally(() => { running = undefined })
    }
    return running
  }
}
