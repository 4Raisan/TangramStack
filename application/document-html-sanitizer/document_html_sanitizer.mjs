export function createDocumentSanitizer(window, createDOMPurify) {
  const purify = createDOMPurify(window)
  if (!purify.isSupported) throw new Error('DOMPurify could not initialize')
  return html => {
    if (typeof html !== 'string') throw new TypeError('Expected HTML string')
    return purify.sanitize(html, {
      ALLOWED_TAGS: [
        'p', 'div', 'span', 'br', 'hr', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
        'ul', 'ol', 'li', 'dl', 'dt', 'dd', 'pre', 'code', 'blockquote',
        'b', 'strong', 'i', 'em', 'u', 's', 'sub', 'sup',
        'table', 'caption', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td',
      ],
      ALLOWED_ATTR: ['colspan', 'rowspan', 'scope'],
      ALLOW_DATA_ATTR: false,
      ALLOW_ARIA_ATTR: false,
    })
  }
}
