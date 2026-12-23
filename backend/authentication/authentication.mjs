export async function verifySession(token, verify, lookup) {
  if (!token) throw new Error('Missing token')
  const claims = await verify(token)
  if (!Number.isSafeInteger(claims?.id) || claims.id < 1) throw new Error('Invalid identity')
  const user = await lookup(claims.id)
  if (user?.active !== true || user.id !== claims.id) throw new Error('Inactive account')
  if (!Number.isSafeInteger(claims.tokenVersion) || user.tokenVersion !== claims.tokenVersion) {
    throw new Error('Revoked session')
  }
  return user
}
