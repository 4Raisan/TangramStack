export function worker(web, maintain) {
  return {
    fetch(request, env, ctx) {
      return web.fetch(request, env, ctx)
    },
    async scheduled(controller, env, ctx) {
      await maintain(env, controller, ctx)
    }
  }
}
