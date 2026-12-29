export async function repositories(get, login, page = 1, size = 30) {
  if (typeof login !== 'string' || !/^[a-z0-9-]+$/i.test(login)) throw new Error('Invalid login')
  if (!Number.isSafeInteger(page) || page < 1 || !Number.isInteger(size) || size < 1 || size > 100) {
    throw new RangeError('Invalid page or size')
  }
  const query = new URLSearchParams({ type: 'owner', sort: 'updated', page, per_page: size })
  const rows = await get('/users/' + login + '/repos?' + query)
  if (!Array.isArray(rows)) throw new TypeError('Expected repository list')
  return rows.filter(row => row.private === false &&
    row.owner?.login?.toLowerCase() === login.toLowerCase())
}
