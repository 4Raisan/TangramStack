export function wrap(text, width, measure) {
  if (!Number.isFinite(width) || width <= 0) throw new RangeError('Invalid width')
  const segments = new Intl.Segmenter(undefined, { granularity: 'grapheme' })
  const lines = []
  let line = ''
  for (const word of text.match(/\S+/gu) ?? []) {
    const candidate = line ? line + ' ' + word : word
    if (measure(candidate) <= width) {
      line = candidate
      continue
    }
    if (line) lines.push(line)
    line = ''
    for (const { segment } of segments.segment(word)) {
      if (line && measure(line + segment) > width) {
        lines.push(line)
        line = ''
      }
      line += segment
    }
  }
  if (line) lines.push(line)
  return lines
}
