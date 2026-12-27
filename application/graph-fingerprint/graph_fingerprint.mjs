export function fingerprintDocument(document) {
  const text = JSON.stringify([
    document?.schemaVersion ?? 'codeweb/1',
    (document?.nodes ?? []).map(({ id, kind }) => [id, kind]),
    (document?.edges ?? []).map(({ source, target, kind, id }) => [source, target, kind, id]),
  ])
  let hash = 2166136261
  for (let index = 0; index < text.length; index++) {
    hash = Math.imul(hash ^ text.charCodeAt(index), 16777619)
  }
  return 'kg-' + (hash >>> 0).toString(16).padStart(8, '0')
}
