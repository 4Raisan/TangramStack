import assert from 'node:assert/strict'
import * as api from './local_media_url.mjs'

const load = async () => ({ convertFileSrc: path => 'asset://local/' + encodeURIComponent(path) })
assert.equal(await api.mediaUrl('clip 1.mp4', () => false), '')
assert.equal(await api.mediaUrl('clip 1.mp4', () => true, load), 'asset://local/clip%201.mp4')
console.log('Passed')
