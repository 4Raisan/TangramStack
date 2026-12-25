export async function openStore(name, factories, methods = ['get', 'put', 'remove']) {
  const create = factories.get(name)
  if (typeof create !== 'function') throw new Error('Unknown storage provider')
  const store = await create()
  for (const method of methods) {
    if (typeof store?.[method] !== 'function') {
      throw new TypeError('Missing storage method: ' + method)
    }
  }
  return store
}
