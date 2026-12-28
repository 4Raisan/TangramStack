export function chartPoints(rows, xField, yField) {
  const points = [];
  for (const row of rows) {
    const x = row[xField];
    const y = row[yField];
    if (Number.isFinite(x) && Number.isFinite(y)) points.push({ row, x, y });
  }
  return {
    points,
    emptyMessage: points.length ? null : 'No results for the selected metrics.',
  };
}
