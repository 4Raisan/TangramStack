export function subscribe(url, handlers, resync, Source = EventSource) {
  const stream = new Source(url)
  let connected = false
  const opened = () => {
    if (connected) resync?.()
    connected = true
  }
  const listeners = [['open', opened], ...Object.entries(handlers)]
  for (const [name, fn] of listeners) stream.addEventListener(name, fn)
  return () => {
    for (const [name, fn] of listeners) stream.removeEventListener(name, fn)
    stream.close()
  }
}
