export function thumbnails(load, render) {
  let current
  function cancel() {
    current?.abort()
    current = undefined
  }
  async function refresh(items) {
    cancel()
    const controller = new AbortController()
    current = controller
    const { signal } = controller
    try {
      for (const item of [...items]) {
        if (signal.aborted) return
        const image = await load(item, signal)
        if (!signal.aborted) render(item, image)
      }
    } catch (error) {
      if (!signal.aborted) throw error
    } finally {
      if (current === controller) current = undefined
    }
  }
  return { refresh, cancel }
}
