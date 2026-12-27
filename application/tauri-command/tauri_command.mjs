/**
 * @template T
 * @param {string} name
 * @param {(value: unknown) => T} decode
 * @param {() => Promise<{invoke: (command: string, args: object) => Promise<unknown>}>} [load]
 * @returns {(args?: object) => Promise<T>}
 */
export function command(name, decode, load = () => import('@tauri-apps/api/core')) {
  return async (args = {}) => {
    const core = await load()
    return decode(await core.invoke(name, args))
  }
}
