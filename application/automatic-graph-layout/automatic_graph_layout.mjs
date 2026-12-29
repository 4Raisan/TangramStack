const layers = ['Data', 'Auth & middleware', 'Services', 'Routes & entrypoints', 'Endpoints',
  'API calls', 'UI', 'Other files', 'Dependencies']

function architectureLayer(node) {
  const kind = node.kind ?? ''
  const path = String(node.source?.path ?? node.label ?? '').toLowerCase()
  if (/model|enum|schema|database|table/.test(kind)) return 'Data'
  if (kind === 'route') return 'Endpoints'
  if (kind === 'api-call') return 'API calls'
  if (/external|dependency|unresolved/.test(kind) || ['external', 'unresolved'].includes(node.group)) return 'Dependencies'
  if (/middleware|(?:^|\/)auth\//.test(path)) return 'Auth & middleware'
  if (/service|(?:^|\/)jobs\//.test(path)) return 'Services'
  if (/route|controller|server\.[^.]+$/.test(path)) return 'Routes & entrypoints'
  if (node.group === 'ui' || /frontend|(?:^|\/)(?:pages|components)\/|\.[jt]sx$/.test(path)) return 'UI'
  return 'Other files'
}

function defaultDimensions(node) {
  return { width: 30 + Math.min(String(node.label ?? node.id).length, 34) * 8, height: 52 }
}

function boundedSize(value) {
  return Number.isFinite(value) && value > 0 && value <= 10_000
}

export function computeLayout(document, options = {}) {
  const { gap = 24, dimensions = defaultDimensions, positions: saved = document.positions ?? {} } = options
  if (!boundedSize(gap)) throw new RangeError('Gap must be greater than zero and at most 10000')
  const positions = Object.create(null)
  const layerRadii = Object.create(null)
  const buckets = new Map(layers.map(layer => [layer, []]))
  const seen = new Set()
  const placed = []
  let bottom = -Infinity

  function place(card, x, y) {
    positions[card.id] = { x, y }
    placed.push({ ...card, x, y })
    bottom = Math.max(bottom, y + card.height / 2)
  }

  const cards = [...document.nodes].sort((left, right) => left.id.localeCompare(right.id))
  for (const node of cards) {
    if (seen.has(node.id)) throw new TypeError('Node IDs must be unique')
    seen.add(node.id)
    const { width, height } = dimensions(node)
    if (!boundedSize(width) || !boundedSize(height)) throw new RangeError('Card dimensions must be greater than zero and at most 10000')
    const card = { id: node.id, width, height }
    const layer = architectureLayer(node)
    buckets.get(layer).push(card)
    const point = Object.hasOwn(saved, node.id) ? saved[node.id] : undefined
    if (Number.isFinite(point?.x) && Number.isFinite(point?.y) && Math.abs(point.x) <= 1e9 && Math.abs(point.y) <= 1e9) {
      place(card, point.x, point.y)
    }
  }
  const populated = [...buckets].filter(([, bucket]) => bucket.length).sort(([, left], [, right]) => left.length - right.length)
  let pitch = gap
  for (const [index, [, bucket]] of populated.entries()) {
    const diameter = bucket.reduce((largest, card) => Math.max(largest, Math.hypot(card.width, card.height)), 0)
    const chordPitch = (diameter + gap) / (2 * Math.sin(Math.PI / (bucket.length + 1)) * (index + 1))
    pitch = Math.max(pitch, diameter + gap, chordPitch)
  }

  for (const [index, [layer, bucket]] of populated.entries()) {
    const radius = pitch * (index + 1)
    layerRadii[layer] = radius
    for (const [slot, card] of bucket.entries()) {
      if (Object.hasOwn(positions, card.id)) continue
      const angle = -Math.PI / 2 + (slot + 1) * 2 * Math.PI / (bucket.length + 1)
      const x = Math.cos(angle) * radius
      let y = Math.sin(angle) * radius
      const overlaps = placed.some(other =>
        Math.abs(x - other.x) < (card.width + other.width) / 2 + gap &&
        Math.abs(y - other.y) < (card.height + other.height) / 2 + gap)
      if (overlaps) y = bottom + gap + card.height / 2
      place(card, x, y)
    }
  }
  return { positions, layerRadii }
}
