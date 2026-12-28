export function selectedText(viewer) {
  const doc = viewer.ownerDocument
  const field = doc.activeElement
  if (viewer.contains(field) && field.tagName === 'TEXTAREA') {
    return field.value.slice(field.selectionStart, field.selectionEnd)
  }
  const selection = doc.getSelection()
  if (!selection || selection.rangeCount !== 1 || selection.isCollapsed) return ''
  const range = selection.getRangeAt(0)
  if (!viewer.contains(range.commonAncestorContainer)) return ''
  const lines = viewer.querySelectorAll('[data-line-text]')
  if (!lines.length) return range.toString()
  const result = []
  for (const line of lines) {
    if (!range.intersectsNode(line)) continue
    const part = doc.createRange()
    part.selectNodeContents(line)
    if (line.contains(range.startContainer)) part.setStart(range.startContainer, range.startOffset)
    if (line.contains(range.endContainer)) part.setEnd(range.endContainer, range.endOffset)
    result.push(part.toString())
  }
  return result.join('\n')
}
