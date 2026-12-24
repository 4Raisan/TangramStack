export function slug(title, max = 120) {
  if (!Number.isSafeInteger(max) || max < 1) throw RangeError('Invalid length')
  const clean = title.normalize('NFKD').replace(/\p{Mark}/gu, '').toLowerCase()
    .replace(/[^a-z0-9]+/g, '-').replace(/^-+/, '').slice(0, max).replace(/-+$/, '')
  return clean || 'post'.slice(0, max)
}
