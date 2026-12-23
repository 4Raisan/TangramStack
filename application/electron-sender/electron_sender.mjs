export function guard(getWindow, trustedUrl, handler) {
  return (event, ...args) => {
    const win = getWindow()
    const frame = event?.senderFrame
    if (!win || win.isDestroyed() || !frame || event.sender !== win.webContents ||
        frame !== win.webContents.mainFrame || !trustedUrl(frame.url)) {
      throw Error('Untrusted IPC sender')
    }
    return handler(event, ...args)
  }
}
