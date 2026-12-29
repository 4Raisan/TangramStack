import { createRequire } from 'node:module'

const require = createRequire(import.meta.url)
const { marked } = require('marked')
const sanitize = require('sanitize-html')

export function excerpt(body, format, limit = 500) {
  if (!Number.isSafeInteger(limit) || limit < 0) throw new RangeError('Invalid excerpt length')
  if (!['markdown', 'html'].includes(format)) throw new TypeError('Unknown input format')
  const html = format === 'markdown' ? marked.parse(body, { async: false }) : body
  const parts = []
  sanitize(html, {
    allowedTags: [], allowedAttributes: {},
    textFilter(part) { parts.push(part); return '' }
  })
  const text = parts.join(' ')
  const decoded = text.replaceAll('&lt;', '<').replaceAll('&gt;', '>')
    .replaceAll('&amp;', '&').replace(/\s+/gu, ' ').trim()
  const graphemes = new Intl.Segmenter(undefined, { granularity: 'grapheme' })
  let count = 0
  for (const part of graphemes.segment(decoded)) {
    if (count++ === limit) return decoded.slice(0, part.index)
  }
  return decoded
}
