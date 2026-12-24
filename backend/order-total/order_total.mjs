export function matches(order, amount, currency, digits = 2) {
  if (!Number.isSafeInteger(order.minor) || order.minor < 0 ||
      typeof currency !== 'string' || !/^[A-Z]{3}$/.test(currency) ||
      order.currency !== currency || !Number.isInteger(digits) || digits < 0 || digits > 6) return false
  if (typeof amount !== 'string' || !/^\d{1,16}(?:\.\d{1,6})?$/.test(amount)) return false
  const [whole, fraction = ''] = amount.split('.')
  if (fraction.length > digits) return false
  return BigInt(whole + fraction.padEnd(digits, '0')) === BigInt(order.minor)
}
