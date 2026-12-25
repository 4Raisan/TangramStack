import assert from 'node:assert/strict'
import * as api from './status_pill.mjs'

const root = {
  style: {}, setAttribute(key, value) { this[key] = value },
  ownerDocument: { createElement: () => ({ style: {}, setAttribute() {} }) },
  replaceChildren(...items) { this.items = items }
}
const update = api.statusPill(root)
update('Idle')
update('Connected', 'green')
assert.equal(root.role, 'status')
assert.equal(root.items[1].textContent, 'Connected')
assert.equal(root.items[0].style.backgroundColor, 'green')
console.log('Passed')
