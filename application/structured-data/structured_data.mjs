export function jsonLd(fields) {
  if (!fields || typeof fields !== 'object' || Array.isArray(fields)) throw TypeError('Expected an object')
  return JSON.stringify({ ...fields, '@context': 'https://schema.org' }).replaceAll('<', '\\u003c')
}
