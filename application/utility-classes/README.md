<h1><img src="assets/banner.svg" width="100%" alt="Utility Class Merger"></h1>

Combine conditional CSS classes and resolve competing Tailwind utilities in a single helper.

![Inputs → Conditions → Conflicts → Output](assets/architecture.svg)

## Use in your project

Copy [utility_classes.mjs](utility_classes.mjs) into your project. Install dependencies with npm install clsx@2 tailwind-merge@3 for Tailwind CSS 4. This Node module uses createRequire. For browser bundlers import clsx and twMerge directly. Configure custom utility groups separately.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './utility_classes.mjs'

assert.equal(api.classes('px-2', false, { hidden: false }, 'px-4'), 'px-4')
assert.equal(api.classes('p-2', ['md:p-3', 'p-4']), 'md:p-3 p-4')
console.log('Passed')
```

## Source

Adapted from [Sprinkle · src/lib/utils.ts line 4](https://github.com/4Raisan/Sprinkle/blob/46decd97a0d163bc147eaf8f6d288a10ad9462af/src/lib/utils.ts#L4) by Rashen Anupama (4Raisan). Inventory T114 · [MIT license](../../LICENSE).
