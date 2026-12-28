import assert from 'node:assert/strict'
import * as api from './markdown_boundary.mjs'

assert.match(api.render('**Hello**', 'markdown'), /<strong>Hello<\/strong>/)
for (const format of ['html', 'markdown']) {
  const result = api.render('<p style="color:red">Hello</p>', format)
  assert.equal(result.trim(), '<p>Hello</p>')
}
assert.throws(() => api.render('hello', 'unknown'))
console.log('Passed')
