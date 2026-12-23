<h1><img src="assets/banner.svg" width="100%" alt="Task Edit Policy"></h1>

Require restoration before editing an archived task and restrict text edits to its author or project owner.

![Actor ID → Archive check → Check role → HTTP status](assets/architecture.svg)

## Use in your project

Copy [task_edit_policy.mjs](task_edit_policy.mjs) into your project. Call after checking project membership. Supply trusted task and project records from the same project, with nonempty string IDs. Recheck archive state and permissions in the write transaction to handle concurrent changes.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './task_edit_policy.mjs'

const project = { id: 'p', ownerId: 'owner' }
const task = { projectId: 'p', authorId: 'writer', archived: false }
assert.equal(api.editStatus('writer', task, project), 200)
assert.equal(api.editStatus('owner', task, project), 200)
assert.equal(api.editStatus('reader', task, project), 403)
assert.equal(api.editStatus('owner', { ...task, archived: true }, project), 409)
assert.equal(api.editStatus('writer', task, { ...project, id: 'other' }), 403)
assert.equal(api.editStatus(null, task, project), 401)
console.log('Passed')
```

## Source

Adapted from [YakKeeper · src/lib/hub-tasks.ts line 50](https://github.com/4Raisan/YakKeeper/blob/50ea8b10362fb04a5246a28b185ae5d3eb791352/src/lib/hub-tasks.ts#L50) by Rashen Anupama (4Raisan). Inventory T107 · [MIT license](../../LICENSE).
