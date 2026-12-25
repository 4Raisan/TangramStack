export function textEncoding(bytes, { partial = false } = {}) {
  if (!(bytes instanceof Uint8Array)) throw new TypeError('Expected bytes')
  const [first, second, third, fourth] = bytes
  if ((first === 0xff && second === 0xfe && third === 0 && fourth === 0) ||
      (first === 0 && second === 0 && third === 0xfe && fourth === 0xff)) return null
  let encoding = 'utf-8'
  if (first === 0xff && second === 0xfe) encoding = 'utf-16le'
  if (first === 0xfe && second === 0xff) encoding = 'utf-16be'
  let text
  try {
    text = new TextDecoder(encoding, { fatal: true }).decode(bytes, { stream: partial })
  } catch {
    return null
  }
  let controls = 0
  for (const char of text) {
    const point = char.charCodeAt(0)
    if (point === 0) return null
    if (point < 0x09 || (point > 0x0d && point < 0x20) || point === 0x7f) controls++
  }
  return controls <= text.length * 0.02 ? encoding : null
}
