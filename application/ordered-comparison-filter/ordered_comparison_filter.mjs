export function compareRows(groups, order, visible, keyOf) {
  const visibleKeys = new Set(visible);
  const selection = [...new Set(order)].filter(key => visibleKeys.has(key));
  return groups.map(group => {
    const byKey = new Map();
    for (const row of group) {
      const key = keyOf(row);
      if (!byKey.has(key)) byKey.set(key, row);
    }
    return selection.filter(key => byKey.has(key)).map(key => byKey.get(key));
  });
}
