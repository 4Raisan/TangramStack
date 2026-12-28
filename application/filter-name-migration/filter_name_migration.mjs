export function migrateFilters(saved, names, aliases = new Map()) {
  const allowed = new Set(names);
  function remap(items, fallback) {
    const selected = Array.isArray(items) ? items : fallback;
    return [...new Set(selected.map(name => aliases.get(name) ?? name)
      .filter(name => allowed.has(name)))];
  }
  return {
    ...saved,
    order: [...new Set([...remap(saved?.order, []), ...allowed])],
    visible: remap(saved?.visible, names),
  };
}
