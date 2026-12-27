export function createOffsetLocator(text) {
  const starts = [0]
  for (let offset = 0; offset < text.length; offset++) {
    if (text.charCodeAt(offset) === 10) starts.push(offset + 1)
  }
  return function lineAt(offset) {
    if (!Number.isInteger(offset) || offset < 0 || offset > text.length) {
      throw new RangeError('Offset is outside the source')
    }
    let low = 0
    let high = starts.length
    while (low + 1 < high) {
      const middle = Math.floor((low + high) / 2)
      if (starts[middle] <= offset) low = middle
      else high = middle
    }
    return low + 1
  }
}
