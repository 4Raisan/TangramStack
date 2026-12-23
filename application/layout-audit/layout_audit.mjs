export function audit(boxes, width, height) {
  const outside = [], overlaps = []
  for (const [i, a] of boxes.entries()) {
    if (![a.x, a.y, a.width, a.height].every(Number.isFinite) || a.width <= 0 || a.height <= 0) {
      throw RangeError('Invalid rectangle')
    }
    if (a.x < 0 || a.y < 0 || a.x + a.width > width || a.y + a.height > height) outside.push(a.id)
    for (let j = 0; j < i; j++) {
      const b = boxes[j]
      if (a.x < b.x + b.width && b.x < a.x + a.width &&
          a.y < b.y + b.height && b.y < a.y + a.height) overlaps.push([b.id, a.id])
    }
  }
  return { outside, overlaps }
}
