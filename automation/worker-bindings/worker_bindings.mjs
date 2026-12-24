export function configure(config, { name, database, namespace, db = 'DB', kv = 'SESSION' }) {
  if (!name || config.name !== name || !database?.trim() || !namespace?.trim()) {
    throw Error('Missing IDs or wrong Worker')
  }
  const result = structuredClone(config)
  function binding(list, key) {
    const matches = list?.filter(item => item.binding === key)
    if (matches?.length !== 1) throw Error('Expected one binding for ' + key)
    return matches[0]
  }
  binding(result.d1_databases, db).database_id = database
  binding(result.kv_namespaces, kv).id = namespace
  return result
}
