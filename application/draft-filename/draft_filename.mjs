import { createHash } from 'node:crypto'
import { posix, win32 } from 'node:path'

export function draftFilename(filePath, windows = process.platform === 'win32') {
  const path = windows ? win32 : posix
  if (typeof filePath !== 'string' || filePath.includes('\0') || !path.isAbsolute(filePath)) {
    throw new TypeError('Expected an absolute document path')
  }
  if (windows && !/^(?:[a-z]:[\\/]|[\\/]{2}[^?.\\/][^\\/]*[\\/][^\\/]+)/i.test(filePath)) {
    throw new TypeError('Expected a Windows drive or UNC share')
  }
  const normalized = path.normalize(filePath)
  const key = windows ? normalized.toLowerCase() : normalized
  return createHash('sha256').update(key).digest('hex').slice(0, 32) + '.json'
}
