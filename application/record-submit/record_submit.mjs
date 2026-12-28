export async function submit(request, collection, data, id = null) {
  const editing = id !== null
  const key = String(id)
  if (editing && (!key.trim() || key === '.' || key === '..')) throw new Error('Invalid ID')
  const base = collection.replace(/\/+$/, '')
  const url = editing ? base + '/' + encodeURIComponent(key) : base
  const response = await request(url, {
    method: editing ? 'PATCH' : 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  })
  if (!response.ok) throw new Error('Save failed with status ' + response.status)
  return response
}
