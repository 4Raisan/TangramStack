export function controls({ busy, close, minimize }) {
  return {
    minimize: () => minimize(),
    close() {
      if (busy()) return false
      close()
      return true
    }
  }
}
