export function cover(w, h, width, height) {
  if (![w, h, width, height].every(v => Number.isSafeInteger(v) && v > 0)) {
    throw new RangeError('Invalid dimensions')
  }
  const scale = Math.max(width / w, height / h)
  return [(width - w * scale) / 2, (height - h * scale) / 2, w * scale, h * scale]
}

export async function crop(file, width = 1200, height = 400, maxBytes = 8388608) {
  if (!['image/png', 'image/jpeg', 'image/webp'].includes(file.type) || file.size > maxBytes) {
    throw new TypeError('Unsupported image or size')
  }
  const image = await createImageBitmap(file)
  try {
    const box = cover(image.width, image.height, width, height)
    const canvas = document.createElement('canvas')
    canvas.width = width
    canvas.height = height
    canvas.getContext('2d').drawImage(image, ...box)
    return canvas
  } finally {
    image.close()
  }
}
