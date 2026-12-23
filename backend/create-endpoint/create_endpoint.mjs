export function createEndpoint(session, validate, insert) {
  return async request => {
    if (request.method !== 'POST') return new Response(null, { status: 405, headers: { Allow: 'POST' } })
    const user = await session(request)
    if (!user) return new Response(null, { status: 401 })
    let body
    try { body = await request.json() }
    catch { return new Response(null, { status: 400 }) }
    const fields = await validate(body)
    if (fields == null) return new Response(null, { status: 422 })
    return Response.json(await insert(user, fields), { status: 201 })
  }
}
