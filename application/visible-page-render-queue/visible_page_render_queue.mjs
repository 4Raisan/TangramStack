export function pageRenderQueue(render, publish) {
  let pending = []
  let wanted = new Set()
  let generation = 0
  let active
  const rendered = new Set()

  async function drain() {
    const errors = []
    try {
      while (pending.length) {
        const page = pending.shift()
        if (rendered.has(page.id)) continue
        const revision = generation
        try {
          const result = await render(page)
          if (revision === generation && wanted.has(page.id)) {
            publish(page, result)
            if (revision === generation) rendered.add(page.id)
          }
        } catch (error) {
          if (revision === generation && wanted.has(page.id)) errors.push(error)
        }
      }
      if (errors.length) throw new AggregateError(errors, 'Page rendering failed')
    } finally {
      active = undefined
    }
  }

  function update(pages, top, height, margin = 600) {
    if (![top, height, margin].every(Number.isFinite) || height < 0 || margin < 0) {
      throw new RangeError('Expected finite viewport geometry and nonnegative height and margin')
    }
    const bottom = top + height
    const center = top + height / 2
    const distance = page => Math.abs((page.top + page.bottom) / 2 - center)
    pending = height === 0 ? [] : pages
      .filter(page => page.bottom > top - margin && page.top < bottom + margin)
      .sort((a, b) => distance(a) - distance(b))
    wanted = new Set(pending.map(page => page.id))
    active ??= Promise.resolve().then(drain)
    return active
  }

  function reset() {
    generation++
    pending = []
    wanted.clear()
    rendered.clear()
  }

  return { update, reset, forget: id => rendered.delete(id) }
}
