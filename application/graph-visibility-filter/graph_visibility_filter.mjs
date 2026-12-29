const fileKinds = new Set(['file', 'module', 'configuration', 'schema', 'documentation', 'test', 'model', 'enum'])

function selection(value) {
  return value instanceof Set || Array.isArray(value) ? new Set(value) : new Set()
}

function searchText(node) {
  const metadata = Object.values(node.metadata ?? {}).filter(item => typeof item === 'string')
  return [node.label, node.id, node.kind, node.group, node.qualifiedName, node.source?.path, node.file, ...metadata]
    .filter(Boolean).join(' ').toLowerCase()
}

export function getVisibleGraph(document, viewState = {}, limit = 650) {
  if (!Number.isSafeInteger(limit) || limit < 0) throw new RangeError('Expected a non-negative node limit')
  const degree = new Map(document.nodes.map(node => [node.id, 0]))
  const edges = document.edges ?? []
  for (const { source, target } of edges) {
    if (!degree.has(source) || !degree.has(target)) continue
    degree.set(source, degree.get(source) + 1)
    degree.set(target, degree.get(target) + 1)
  }

  const kinds = selection(viewState.activeKinds)
  const groups = selection(viewState.activeGroups)
  const focus = selection(viewState.focusIds)
  const query = String(viewState.search ?? '').trim().toLowerCase()
  const filesOnly = viewState.overviewMode === 'files' && !query && kinds.size === 0
  const candidates = []
  for (const node of document.nodes) {
    if (filesOnly && !fileKinds.has(node.kind)) continue
    if (kinds.size && !kinds.has(node.kind)) continue
    if (groups.size && !groups.has(node.group)) continue
    if (focus.size && !focus.has(node.id)) continue
    const connections = degree.get(node.id)
    if (viewState.isolationMode === 'isolated' && connections > 0) continue
    if (viewState.isolationMode === 'connected' && connections === 0) continue
    const text = query ? searchText(node) : ''
    if (query && !text.includes(query)) continue
    candidates.push({ id: node.id, connections, prefixMatch: query !== '' && text.startsWith(query) })
  }
  if (candidates.length > limit) {
    const selected = viewState.selectedId
    candidates.sort((left, right) =>
      Number(right.id === selected) - Number(left.id === selected) ||
      Number(right.prefixMatch) - Number(left.prefixMatch) ||
      right.connections - left.connections || left.id.localeCompare(right.id))
  }
  const nodeIds = new Set(candidates.slice(0, limit).map(node => node.id))
  const edgeKinds = selection(viewState.activeEdgeKinds)
  const edgeIds = new Set()
  for (const edge of edges) {
    if (!nodeIds.has(edge.source) || !nodeIds.has(edge.target)) continue
    if (edgeKinds.size && !edgeKinds.has(edge.kind)) continue
    if (viewState.showInferred === false && edge.inferred === true) continue
    edgeIds.add(edge.id)
  }
  return { nodeIds, edgeIds }
}
