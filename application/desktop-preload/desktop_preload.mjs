export function exposeDesktop(contextBridge, ipcRenderer) {
  contextBridge.exposeInMainWorld('desktop', {
    getVersion: () => ipcRenderer.invoke('get-version'),
    checkUpdates: (force = false) => ipcRenderer.invoke('check-updates', force === true),
    onUpdateStatus(callback) {
      if (typeof callback !== 'function') throw new TypeError('Expected a listener')
      const listener = (_event, status) => callback(status)
      ipcRenderer.on('update-status', listener)
      return () => ipcRenderer.removeListener('update-status', listener)
    },
  })
}
