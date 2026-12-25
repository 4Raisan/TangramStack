export function popupShade(layer) {
  let owner
  layer.hidden = true
  layer.setAttribute('aria-hidden', 'true')
  Object.assign(layer.style, {
    position: 'absolute', inset: '0', background: 'rgb(0 0 0 / 32%)',
    pointerEvents: 'none'
  })
  return function show() {
    const token = Symbol()
    owner = token
    layer.hidden = false
    return () => {
      if (owner !== token) return
      layer.hidden = true
      owner = undefined
    }
  }
}
