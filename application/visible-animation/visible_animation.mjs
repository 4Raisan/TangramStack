export function animate(element, draw, host = window) {
  const doc = host.document
  let visible = false
  let stopped = false
  let frame = null
  function update() {
    if (stopped || doc.hidden || !visible) {
      if (frame !== null) host.cancelAnimationFrame(frame)
      frame = null
    } else if (frame === null) {
      frame = host.requestAnimationFrame(tick)
    }
  }
  function tick(time) {
    frame = null
    if (!stopped && visible && !doc.hidden) draw(time)
    update()
  }
  const observer = new host.IntersectionObserver(entries => {
    visible = entries.at(-1).isIntersecting
    update()
  })
  doc.addEventListener('visibilitychange', update)
  observer.observe(element)
  return () => {
    stopped = true
    update()
    observer.disconnect()
    doc.removeEventListener('visibilitychange', update)
  }
}
