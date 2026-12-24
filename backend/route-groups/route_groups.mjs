export async function mount(app, registry, enabled) {
  const names = [...new Set(enabled)]
  for (const name of names) {
    if (!Object.hasOwn(registry, name)) throw Error('Unknown route group')
  }
  const routers = await Promise.all(names.map(name => registry[name].load()))
  names.forEach((name, index) => app.use(registry[name].path, routers[index]))
  return names
}
