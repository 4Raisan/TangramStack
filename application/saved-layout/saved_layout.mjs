export function restore(raw, panes, fallback) {
  const remaining = new Set(panes)
  function valid(node) {
    if (typeof node === 'string') return remaining.delete(node)
    return node && !Array.isArray(node) && ['x', 'y'].includes(node.axis) &&
      Number.isFinite(node.fraction) && node.fraction >= 0.15 && node.fraction <= 0.85 &&
      valid(node.first) && valid(node.second)
  }
  try {
    const tree = JSON.parse(raw)
    if (valid(tree) && !remaining.size) return tree
  } catch (error) {
    if (!(error instanceof SyntaxError || error instanceof RangeError)) throw error
  }
  return structuredClone(fallback)
}
