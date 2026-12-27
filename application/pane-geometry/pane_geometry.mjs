export function layout(tree, visible, width, height) {
  if (![width, height].every(n => Number.isSafeInteger(n) && n >= 0)) {
    throw new RangeError('Invalid dimensions')
  }
  const boxes = new Map()
  function prune(node) {
    if (typeof node === 'string') return visible.has(node) ? node : null
    const first = prune(node.first)
    const second = prune(node.second)
    if (first === null || second === null) return first ?? second
    return { ...node, first, second }
  }
  function place(node, x, y, w, h) {
    if (node === null) return
    if (typeof node === 'string') {
      boxes.set(node, { x, y, width: w, height: h })
      return
    }
    const horizontal = node.axis === 'x'
    const size = Math.round((horizontal ? w : h) * node.fraction)
    if (horizontal) {
      place(node.first, x, y, size, h)
      place(node.second, x + size, y, w - size, h)
    } else {
      place(node.first, x, y, w, size)
      place(node.second, x, y + size, w, h - size)
    }
  }
  place(prune(tree), 0, 0, width, height)
  return boxes
}
