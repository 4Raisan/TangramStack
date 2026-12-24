const invalid = new Set(['SESSION_REVOKED', 'ACCOUNT_DISABLED', 'INVALID_SESSION'])

export function cleanup(status, code, storage, logout, keys = ['token', 'user']) {
  if (status !== 401 && !(status === 403 && invalid.has(code))) return false
  try {
    for (const key of keys) storage.removeItem(key)
  } finally {
    logout()
  }
  return true
}
