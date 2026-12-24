export async function probe(origin, paths = ['/', '/rss.xml', '/sitemap.xml', '/robots.txt'],
                            { attempts = 3, timeout = 10000, send = fetch } = {}) {
  const base = new URL(origin)
  if (base.protocol !== 'https:' || !Number.isSafeInteger(attempts) || attempts < 1) {
    throw Error('Invalid probe settings')
  }
  const results = new Map()
  for (const path of paths) {
    const url = new URL(path, base)
    if (url.origin !== base.origin) throw Error('Unexpected origin')
    for (let i = 1; i <= attempts; i++) {
      try {
        const res = await send(url, { signal: AbortSignal.timeout(timeout), redirect: 'manual' })
        await res.body?.cancel()
        if (!res.ok) throw Error(path + ' returned ' + res.status)
        results.set(path, res.status)
        break
      } catch (error) {
        if (i === attempts) throw error
      }
    }
  }
  return results
}
