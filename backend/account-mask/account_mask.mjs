export function mask(value, visible = 4) {
  if (!Number.isInteger(visible) || visible < 0 || visible > 4) throw RangeError('Invalid suffix length')
  if (value == null || value === '') return ''
  if (typeof value !== 'string') throw TypeError('Expected text')
  const chars = Array.from(value.replace(/\s/g, ''))
  if (!chars.length) return ''
  if (!visible || chars.length <= visible || value.trim().startsWith('enc:')) return '••••'
  return '••••' + chars.slice(-visible).join('')
}
