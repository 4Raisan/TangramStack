export function resize(canvas, ratio = window.devicePixelRatio, cap = 2) {
  if (![ratio, cap].every(n => Number.isFinite(n) && n > 0)) throw new RangeError('Invalid scale')
  const { clientWidth, clientHeight } = canvas
  if (!clientWidth || !clientHeight) return null
  const scale = Math.min(ratio, cap)
  const width = Math.max(1, Math.round(clientWidth * scale))
  const height = Math.max(1, Math.round(clientHeight * scale))
  const resized = canvas.width !== width || canvas.height !== height
  if (resized) {
    canvas.width = width
    canvas.height = height
  }
  return { resized, scaleX: width / clientWidth, scaleY: height / clientHeight }
}
