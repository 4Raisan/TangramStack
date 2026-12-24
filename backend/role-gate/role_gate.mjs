export function requireRole(...roles) {
  if (!roles.length || roles.some(role => typeof role !== 'string' || !role.trim())) {
    throw TypeError('Supply allowed roles')
  }
  const allowed = new Set(roles)
  return (req, res, next) => {
    if (!req.user) return res.sendStatus(401)
    if (!allowed.has(req.user.role)) return res.sendStatus(403)
    return next()
  }
}
