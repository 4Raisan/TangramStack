export function currentPage(tops, { scrollTop, clientHeight, scrollHeight }) {
  if (!tops.length || ![scrollTop, clientHeight, scrollHeight].every(Number.isFinite) ||
      clientHeight <= 0) return null
  const position = Math.max(0, scrollTop)
  const limit = scrollHeight - clientHeight
  if (limit > 0 && position > 0 && position >= limit - 2) return tops.length

  const middle = position + clientHeight / 2
  let low = 0
  let high = tops.length
  while (low < high) {
    const candidate = low + Math.floor((high - low) / 2)
    if (tops[candidate] <= middle) low = candidate + 1
    else high = candidate
  }
  return Math.max(1, low)
}
