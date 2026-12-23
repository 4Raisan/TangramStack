export async function recheck(order, lookup) {
  if (!order.id || !order.paymentId || !order.currency ||
      !Number.isSafeInteger(order.amount) || order.amount <= 0) throw Error('Invalid order')
  const live = await lookup(order.paymentId)
  if (!live) throw Error('Payment unavailable')
  if (live.orderId !== order.id || live.paymentId !== order.paymentId ||
      live.currency !== order.currency || live.amount !== order.amount) return 'mismatch'
  return live.status === 'settled' ? 'confirmed' : 'unconfirmed'
}
