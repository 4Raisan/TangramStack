export function paddedDomain(values, { floor = 0.01, lower = -Infinity, upper = Infinity } = {}) {
  if (!Number.isFinite(floor) || floor <= 0 || !(lower < upper)) {
    throw new RangeError('Invalid padding or axis limits');
  }
  let min = Infinity;
  let max = -Infinity;
  for (const value of values) {
    if (!Number.isFinite(value) || value < lower || value > upper) {
      throw new RangeError('Value must be finite and lie inside axis limits');
    }
    min = Math.min(min, value);
    max = Math.max(max, value);
  }
  if (min === Infinity) throw new RangeError('Expected at least one observation');
  const padding = Math.max((max - min) * 0.12, Math.abs(max) * 0.03, floor);
  const start = Math.max(lower, min - padding);
  const end = Math.min(upper, max + padding);
  if (!Number.isFinite(start) || !Number.isFinite(end) || !(start < end)) {
    throw new RangeError('Padded range must be finite and nondegenerate');
  }
  return [start, end];
}
