export async function settle(order, event, commit) {
  const current = order.status
  if (event === 'charge' && ['completed', 'refunded'].includes(current)) return 'duplicate'
  if (event === 'refund' && current === 'refunded') return 'duplicate'
  let next
  if (event === 'charge' && current === 'pending') next = 'completed'
  else if (event === 'refund' && current === 'completed') next = 'refunded'
  else throw Error('Unexpected transition')
  return await commit(order.id, current, next) ? 'applied' : 'retry'
}
