function positive(value) {
  if (!['string', 'number'].includes(typeof value) || !/^[1-9]\d*$/.test(String(value)) ||
      !Number.isSafeInteger(Number(value))) throw RangeError('Invalid page parameter')
  return Number(value)
}

export function page(query, total, maximum = 100) {
  if (!Number.isSafeInteger(total) || total < 0) throw RangeError('Invalid count')
  const number = positive(query.page ?? 1)
  const limit = Math.min(positive(maximum), positive(query.pageSize ?? query.limit ?? 20))
  const offset = (number - 1) * limit
  if (!Number.isSafeInteger(offset)) throw RangeError('Offset overflow')
  return { number, offset, limit, total, pages: Math.ceil(total / limit) }
}
