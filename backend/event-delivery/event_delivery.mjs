export async function deliver(clients, audience, name, data) {
  const { kind, value } = audience
  if (!['all', 'user', 'role'].includes(kind) || (kind !== 'all' && !value)) {
    throw TypeError('Explicit audience required')
  }
  const targets = [...clients].filter(c => kind === 'all' ||
    (kind === 'user' ? c.userId === value : c.role === value))
  const results = await Promise.allSettled(targets.map(async c => c.send(name, data)))
  return targets.filter((_, i) => results[i].status === 'rejected')
}
