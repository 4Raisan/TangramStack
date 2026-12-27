function overlap(first, second, gap) {
  return [
    (first.width + second.width) / 2 + gap - Math.abs(first.x - second.x),
    (first.height + second.height) / 2 + gap - Math.abs(first.y - second.y),
  ]
}

export function separateNodes(nodes, { gap = 20, passes = 32 } = {}) {
  const positions = nodes.map(node => ({ ...node }))
  for (let pass = 0; pass < passes; pass++) {
    let changed = false
    for (let left = 0; left < positions.length; left++) {
      const a = positions[left]
      for (let right = left + 1; right < positions.length; right++) {
        const b = positions[right]
        if (a.fixed && b.fixed) continue
        const [horizontal, vertical] = overlap(a, b, gap)
        if (horizontal <= 0 || vertical <= 0) continue
        const axis = horizontal < vertical ? 'x' : 'y'
        const direction = Math.sign(a[axis] - b[axis]) || 1
        const distance = direction * (Math.min(horizontal, vertical) + 0.1) / (a.fixed || b.fixed ? 1 : 2)
        if (!a.fixed) a[axis] += distance
        if (!b.fixed) b[axis] -= distance
        changed = true
      }
    }
    if (!changed) break
  }
  const placed = positions.filter(node => node.fixed)
  let bottom = placed.reduce((bound, node) => Math.max(bound, node.y + node.height / 2), -Infinity)
  for (const node of positions) {
    if (node.fixed) continue
    if (placed.some(other => overlap(node, other, gap).every(value => value > 0))) {
      node.y = bottom + gap + node.height / 2 + 0.1
    }
    bottom = Math.max(bottom, node.y + node.height / 2)
    placed.push(node)
  }
  return positions
}
