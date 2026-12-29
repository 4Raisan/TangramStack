export const SCHEMA_VERSION = 'codeweb/1'
const MAX_NODES = 10_000
const MAX_EDGES = 30_000
const MAX_DIAGNOSTICS = 300

function isRecord(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
}

function text(value, limit, fallback = '') {
  if (typeof value !== 'string' && !Number.isFinite(value)) return fallback
  return String(value).replace(/[\x00-\x1f\x7f]/g, ' ').trim().slice(0, limit) || fallback
}

function pathOf(value) {
  return text(value, 600).replaceAll('\\', '/').replace(/^\/+/, '')
}

function positiveLine(value) {
  return Number.isSafeInteger(value) && value > 0 ? value : undefined
}

function sourceOf(value) {
  const path = pathOf(isRecord(value) ? value.path ?? value.file : value)
  if (!path) return undefined
  if (!isRecord(value)) return { path }
  return { path, startLine: positiveLine(value.startLine ?? value.line), endLine: positiveLine(value.endLine) }
}

function metadataOf(value) {
  if (!isRecord(value)) return {}
  const entries = []
  for (const [key, item] of Object.entries(value).slice(0, 100)) {
    const name = text(key, 100)
    if (!name) continue
    if (typeof item === 'string') entries.push([name, text(item, 1200)])
    else if (item === null || typeof item === 'boolean' || Number.isFinite(item)) entries.push([name, item])
  }
  return Object.fromEntries(entries)
}

function positionOf(value) {
  if (!isRecord(value) || !Number.isFinite(value.x) || !Number.isFinite(value.y)) return undefined
  return { x: value.x, y: value.y, pinned: value.pinned === true }
}

export function normalizeGraphDocument(input) {
  if (!isRecord(input) || !Array.isArray(input.nodes)) throw new TypeError('Expected a graph with a nodes array')
  const diagnostics = []
  const report = (severity, code, details = {}) => {
    if (diagnostics.length < MAX_DIAGNOSTICS) diagnostics.push({ severity, code, ...details })
  }
  const rawEdges = Array.isArray(input.edges) ? input.edges : []
  if (input.nodes.length > MAX_NODES) report('warning', 'node-limit')
  if (rawEdges.length > MAX_EDGES) report('warning', 'edge-limit')
  if (input.edges !== undefined && !Array.isArray(input.edges)) report('error', 'invalid-edges')

  const nodes = []
  const nodeIds = new Set()
  const positions = Object.create(null)
  for (const [index, raw] of input.nodes.slice(0, MAX_NODES).entries()) {
    const id = isRecord(raw) ? text(raw.id, 500) : ''
    if (!id) {
      report('error', 'invalid-node-id', { index })
      continue
    }
    if (nodeIds.has(id)) {
      report('error', 'duplicate-node-id', { nodeId: id })
      continue
    }
    const source = sourceOf(raw.source ?? raw.file)
    nodes.push({
      id,
      kind: text(raw.kind ?? raw.type, 120, 'file'),
      label: text(raw.label ?? raw.name, 300, id),
      group: text(raw.group, 120, 'code'),
      qualifiedName: text(raw.qualifiedName ?? raw.qualified_name, 500) || undefined,
      source,
      metadata: metadataOf(raw.metadata)
    })
    nodeIds.add(id)
    if (raw.position !== undefined || raw.x !== undefined || raw.y !== undefined) {
      const position = positionOf(raw.position ?? raw)
      if (position) positions[id] = { ...position, pinned: position.pinned || raw.pinned === true }
      else report('warning', 'invalid-position', { nodeId: id })
    }
  }
  if (isRecord(input.positions)) {
    for (const id of nodeIds) {
      if (!Object.hasOwn(input.positions, id)) continue
      const position = positionOf(input.positions[id])
      if (position) positions[id] = position
      else report('warning', 'invalid-position', { nodeId: id })
    }
  }

  const edges = []
  const edgeIds = new Set()
  const nextSuffix = new Map()
  for (const [index, raw] of rawEdges.slice(0, MAX_EDGES).entries()) {
    const source = isRecord(raw) ? text(raw.source ?? raw.from, 500) : ''
    const target = isRecord(raw) ? text(raw.target ?? raw.to, 500) : ''
    if (!source || !target) {
      report('error', 'invalid-edge-endpoint', { index })
      continue
    }
    if (!nodeIds.has(source) || !nodeIds.has(target)) {
      report('error', 'dangling-edge', { source, target })
      continue
    }
    const kind = text(raw.kind ?? raw.type, 120, 'RELATED')
    const base = text(raw.id, 500, `edge:${index}`)
    let id = base
    let suffix = nextSuffix.get(base) ?? 2
    while (edgeIds.has(id)) {
      const ending = `~${suffix++}`
      id = base.slice(0, 500 - ending.length) + ending
    }
    nextSuffix.set(base, suffix)
    edgeIds.add(id)
    const edge = { id, source, target, kind, label: text(raw.label, 240, kind), metadata: metadataOf(raw.metadata) }
    const evidence = isRecord(raw.evidence) ? sourceOf(raw.evidence) : undefined
    const extractor = text(isRecord(raw.evidence) ? raw.evidence.extractor : raw.evidence, 160)
    if (evidence || extractor) edge.evidence = { ...evidence, extractor: extractor || undefined }
    if (typeof raw.inferred === 'boolean') edge.inferred = raw.inferred
    if (Number.isFinite(raw.confidence) && raw.confidence >= 0 && raw.confidence <= 1) edge.confidence = raw.confidence
    else if (raw.confidence !== undefined) report('warning', 'invalid-confidence', { edgeId: id })
    edges.push(edge)
  }
  return {
    schemaVersion: SCHEMA_VERSION,
    name: text(input.name, 240, 'Imported graph'),
    nodes: nodes.sort((left, right) => left.id.localeCompare(right.id)),
    edges: edges.sort((left, right) => left.id.localeCompare(right.id)),
    positions,
    diagnostics,
    stats: { totalNodes: nodes.length, totalEdges: edges.length }
  }
}
