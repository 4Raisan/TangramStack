const signatures = [
  ['image/jpeg', '.jpg', [255, 216, 255]],
  ['image/png', '.png', [137, 80, 78, 71, 13, 10, 26, 10]],
  ['application/pdf', '.pdf', [37, 80, 68, 70, 45]]
]

export function extension(bytes, declared, allowed) {
  const match = signatures.find(([, , prefix]) => prefix.every((b, i) => bytes[i] === b))
  return match && match[0] === declared && allowed.includes(declared) ? match[1] : null
}
