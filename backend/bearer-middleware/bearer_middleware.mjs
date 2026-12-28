export function bearer(verify) {
  if (typeof verify !== 'function') throw new TypeError('Expected a session verifier')
  return async function authenticate(req, res, next) {
    const header = req.headers.authorization
    const match = typeof header === 'string' && /^Bearer +([A-Za-z0-9._~+/-]+=*)$/i.exec(header)
    function reject() {
      res.setHeader('WWW-Authenticate', 'Bearer')
      return res.status(401).json({ error: 'Authentication required' })
    }
    if (!match) return reject()
    let user
    try {
      user = await verify(match[1])
    } catch (error) {
      if (error?.statusCode === 401) return reject()
      if (error?.statusCode === 403) return res.status(403).json({ error: 'Access denied' })
      return res.status(503).json({ error: 'Session service unavailable' })
    }
    if (!user || typeof user !== 'object' || Array.isArray(user)) return reject()
    req.user = user
    return next()
  }
}
