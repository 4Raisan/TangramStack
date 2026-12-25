export function titleDrag(label, startDrag) {
  function press(event) {
    if (event.button !== 0 || !event.isPrimary || event.defaultPrevented) return
    if (event.target !== label) return
    event.preventDefault()
    startDrag()
  }
  label.addEventListener('pointerdown', press)
  return () => label.removeEventListener('pointerdown', press)
}
