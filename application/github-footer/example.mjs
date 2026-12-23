import assert from 'node:assert/strict'
import * as api from './github_footer.mjs'

const links = api.footer('4Raisan/YT-Duo')
assert.equal(links[1].url, 'https://github.com/4Raisan/YT-Duo/releases/latest')
assert.throws(() => api.footer('owner/..'))
console.log('Passed')
