import assert from 'node:assert/strict'
import * as api from './sitemap.mjs'

const path = '/list?a=1&b=2'
const xml = api.sitemap('https://example.org', [path], new Map([[path, '2026-01-01']]))
assert.ok(xml.includes('a=1&amp;b=2') && xml.includes('<lastmod>2026-01-01</lastmod>'))
assert.throws(() => api.sitemap('https://example.org', ['//other.example/']))
console.log('Passed')
