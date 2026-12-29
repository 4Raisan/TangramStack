export async function download(blob, name, host = window) {
  if (!name || /[/\\\x00-\x1f]/.test(name) || name === '.' || name === '..') {
    throw new TypeError('Expected a filename')
  }
  if (host.desktop) {
    return host.desktop.saveFile(name, new Uint8Array(await blob.arrayBuffer()))
  }
  const link = host.document.createElement('a')
  const url = host.URL.createObjectURL(blob)
  try {
    link.href = url
    link.download = name
    host.document.body.append(link)
    link.click()
    return true
  } finally {
    link.remove()
    host.setTimeout(() => host.URL.revokeObjectURL(url), 60000)
  }
}
