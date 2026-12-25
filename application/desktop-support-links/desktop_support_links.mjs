export function registerSupportLinks(handleTrusted, openExternal, destinations) {
  const links = [
    ['support-project', new URL(destinations.project)],
    ['open-discussions', new URL(destinations.discussions)],
  ]
  for (const [, url] of links) {
    if (url.protocol !== 'https:' || url.username || url.password) {
      throw new TypeError('Support links require HTTPS URLs without credentials')
    }
  }
  for (const [channel, url] of links) {
    handleTrusted(channel, () => openExternal(url.href))
  }
}
