import assert from 'node:assert/strict'
import * as api from './desktop_support_links.mjs'

const handlers = new Map()
const opened = []
const register = (name, handler) => handlers.set(name, handler)
const open = async url => opened.push(url)
const links = { project: 'https://example.com/project', discussions: 'https://example.com/forum' }
assert.throws(() => api.registerSupportLinks(register, open, { ...links, discussions: 'file:///notes' }))
assert.equal(handlers.size, 0)
api.registerSupportLinks(register, open, links)
await handlers.get('support-project')({}, 'https://elsewhere.test/')
await handlers.get('open-discussions')({})
assert.deepEqual(opened, [links.project, links.discussions])
console.log('Passed')
