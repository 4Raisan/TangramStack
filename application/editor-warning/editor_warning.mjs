export function guard(host, confirmDiscard) {
  let dirty = false
  function warn(event) {
    event.preventDefault()
    event.returnValue = true
  }
  function setDirty(value) {
    dirty = Boolean(value)
    if (dirty) host.addEventListener('beforeunload', warn)
    else host.removeEventListener('beforeunload', warn)
  }
  function close(action) {
    if (dirty && !confirmDiscard()) return false
    action()
    setDirty(false)
    return true
  }
  return { setDirty, close, dispose: () => setDirty(false) }
}
