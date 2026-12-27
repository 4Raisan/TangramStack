export async function mediaUrl(path, isTauri, load = () => import('@tauri-apps/api/core')) {
  if (!path || !isTauri()) return ''
  const core = await load()
  return core.convertFileSrc(path)
}
