export async function snapshot(user, loadActive, loadUsed) {
  const [plans, usage] = await Promise.all([loadActive(user), loadUsed(user)])
  const totals = new Map()
  for (const { category, limit } of plans) {
    const total = (totals.get(category) ?? 0) + limit
    if (!Number.isSafeInteger(total) || !Number.isSafeInteger(limit) || limit < 0) throw Error('Invalid quota')
    totals.set(category, total)
  }
  return [...totals].map(([category, limit]) => {
    const used = usage.get(category) ?? 0
    if (!Number.isSafeInteger(used) || used < 0) throw Error('Invalid usage')
    return { category, limit, used, remaining: Math.max(0, limit - used) }
  })
}
