export function optionalAuth(required) {
  if (typeof required !== 'function') throw new TypeError('Missing authentication middleware')
  return function authenticate(req, res, next) {
    if (req.headers.authorization === undefined) return next()
    return required(req, res, next)
  }
}
