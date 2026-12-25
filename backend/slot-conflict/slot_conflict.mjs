export function translate(error, constraint = 'bookings_no_overlap') {
  const detail = error?.meta ?? error
  if (detail?.code !== '23P01' || detail.constraint !== constraint) throw error
  return { status: 409, code: 'SLOT_TAKEN', message: 'Choose another time.' }
}
