export function repair(saved, graph) {
  const ids = new Set(graph.nodes.map(node => node.id))
  const kinds = new Set(graph.edges.map(edge => edge.kind))
  const positions = Object.create(null)
  for (const [key, point] of Object.entries(saved?.positions ?? {})) {
    if (!ids.has(key) || !Number.isFinite(point?.x) || !Number.isFinite(point?.y)) continue
    positions[key] = { x: point.x, y: point.y, pinned: point.pinned === true }
  }
  function valid(items, allowed) {
    return Array.isArray(items) ? [...new Set(items.filter(item => allowed.has(item)))] : []
  }
  return {
    x: Number.isFinite(saved?.x) ? saved.x : 0,
    y: Number.isFinite(saved?.y) ? saved.y : 0,
    scale: Number.isFinite(saved?.scale) ? Math.max(0.1, Math.min(8, saved.scale)) : 1,
    focusIds: valid(saved?.focusIds, ids),
    activeEdgeKinds: valid(saved?.activeEdgeKinds, kinds),
    positions
  }
}
