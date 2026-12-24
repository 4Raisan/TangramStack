function validate(start, end) {
  if (!Number.isFinite(start) || !Number.isFinite(end) || start >= end) throw RangeError('Invalid interval')
}

export function overlaps(bookings, start, end) {
  validate(start, end)
  return bookings.some(row => {
    validate(row.start, row.end)
    return row.start < end && start < row.end
  })
}
