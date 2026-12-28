import { createRequire } from 'node:module'

const require = createRequire(import.meta.url)
const { marked } = require('marked')
const sanitize = require('sanitize-html')

export function render(body, format) {
  if (typeof body !== 'string' || !['html', 'markdown'].includes(format)) {
    throw new TypeError('Expected HTML or Markdown text')
  }
  const html = format === 'markdown' ? marked.parse(body, { async: false }) : body
  return sanitize(html, {
    allowedTags: ['p', 'h1', 'h2', 'h3', 'ul', 'ol', 'li', 'a', 'strong', 'em',
      'pre', 'code', 'blockquote', 'br', 'hr'],
    allowedAttributes: { a: ['href', 'title'] },
    allowedSchemes: ['https', 'http', 'mailto'],
    allowProtocolRelative: false
  })
}
