export function copyFeedback(write, render, delay = 1500, timers = globalThis) {
  let timer
  let generation = 0
  let disposed = false
  function reset() {
    timers.clearTimeout(timer)
    generation++
  }
  async function copy(text) {
    if (disposed) return
    reset()
    const ticket = generation
    render('copy')
    await write(text)
    if (ticket !== generation) return
    render('copied')
    timer = timers.setTimeout(() => {
      if (ticket === generation) render('copy')
    }, delay)
  }
  return { copy, dispose() { disposed = true; reset() } }
}
