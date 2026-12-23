export function requestGate() {
  let current
  return {
    begin() {
      const ticket = Symbol()
      current = ticket
      return () => ticket === current
    },
    invalidate() { current = undefined }
  }
}
