function escape(value) {
  return value.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
}

export function sitemap(origin, paths, modified = new Map()) {
  const base = new URL(origin)
  if (!['https:', 'http:'].includes(base.protocol)) throw Error('Invalid origin')
  const entries = [...new Set(paths)].map(path => {
    const url = new URL(path, base.origin)
    if (!path.startsWith('/') || url.origin !== base.origin || url.username || url.password || url.hash) {
      throw Error('Expected a public path on this origin')
    }
    const date = modified.get(path)
    if (date && (!/^\d{4}-\d\d-\d\d$/.test(date) || new Date(date).toISOString().slice(0, 10) !== date)) {
      throw Error('Invalid modification date')
    }
    const last = date ? '<lastmod>' + date + '</lastmod>' : ''
    return '<url><loc>' + escape(url.href) + '</loc>' + last + '</url>'
  })
  return '<?xml version="1.0" encoding="UTF-8"?>\n' +
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + entries.join('') + '</urlset>'
}
