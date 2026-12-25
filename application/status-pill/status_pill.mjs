export function statusPill(root) {
  const dot = root.ownerDocument.createElement('span')
  const text = root.ownerDocument.createElement('span')
  dot.setAttribute('aria-hidden', 'true')
  root.setAttribute('role', 'status')
  Object.assign(root.style, {
    display: 'inline-flex', alignItems: 'center', gap: '.5em',
    borderRadius: '2em', padding: '.2em .75em', border: '1px solid currentColor'
  })
  Object.assign(dot.style, { width: '.6em', height: '.6em', borderRadius: '50%' })
  root.replaceChildren(dot, text)
  return (label, color = 'currentColor') => {
    dot.style.backgroundColor = color
    if (text.textContent !== label) text.textContent = label
  }
}
