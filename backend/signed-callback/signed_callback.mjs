export function callback({ verify, lookup, apply }) {
  return async (body, headers) => {
    const event = await verify(body, headers)
    if (!event?.orderId) return 400
    const order = await lookup(event.orderId)
    if (!order || order.id !== event.orderId) return 404
    await apply(order, event)
    return 200
  }
}
