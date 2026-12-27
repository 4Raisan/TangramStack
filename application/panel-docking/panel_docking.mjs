export function dock(tree, source, target, edge) {
  if (!['top', 'bottom', 'left', 'right'].includes(edge)) throw new RangeError('Invalid edge')
  if (source === target) return tree
  let removed = false
  let inserted = false
  function remove(node) {
    if (typeof node === 'string') {
      if (node !== source) return node
      removed = true
      return null
    }
    const first = remove(node.first)
    const second = remove(node.second)
    if (first === null || second === null) return first ?? second
    return { ...node, first, second }
  }
  function insert(node) {
    if (typeof node !== 'string') {
      return { ...node, first: insert(node.first), second: insert(node.second) }
    }
    if (node !== target) return node
    inserted = true
    const before = edge === 'top' || edge === 'left'
    return {
      axis: ['left', 'right'].includes(edge) ? 'x' : 'y', fraction: 0.5,
      first: before ? source : target, second: before ? target : source
    }
  }
  const rest = remove(tree)
  if (!removed || rest === null) return tree
  const result = insert(rest)
  return inserted ? result : tree
}
