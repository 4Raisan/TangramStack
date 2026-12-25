export function publicError(error) {
  if (error?.code === 'STORAGE_SUSPENDED' || /store has been suspended/i.test(error?.message)) {
    return { status: 503, code: 'STORAGE_SUSPENDED', message: 'Storage paused. Contact the operator.' }
  }
  return { status: 503, code: 'STORAGE_UNAVAILABLE', message: 'Storage unavailable. Try again later.' }
}
