export function replaceSection(html, content, name = 'generated') {
  if (!/^[A-Za-z][A-Za-z0-9_]*$/.test(name)) throw new Error('Invalid marker name')
  const start = '<!-- ' + name + ':start -->'
  const end = '<!-- ' + name + ':end -->'
  const left = html.indexOf(start)
  const right = html.indexOf(end)
  if (left < 0 || right < left + start.length || left !== html.lastIndexOf(start) ||
      right !== html.lastIndexOf(end) || content.includes(start) || content.includes(end)) {
    throw new Error('Expected one ordered marker pair')
  }
  return html.slice(0, left + start.length) + '\n' + content + '\n' + html.slice(right)
}
