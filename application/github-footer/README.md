<h1><img src="assets/banner.svg" width="100%" alt="GitHub Footer Links"></h1>

Place a star link and latest-release link together in the footer.

![Owner and repo → Validate slug → Build links → Footer actions](assets/architecture.svg)

## Use in your project

Copy [github_footer.mjs](github_footer.mjs) into your project. Bind the labels and URLs to links in a footer. The repository link lets visitors star the project. GitHub resolves releases/latest to a stable release when available.

## Run the example

Use Node.js 20+ for the example. Run [the example](example.mjs) beside the implementation with `node example.mjs`. It prints `Passed` when the checks succeed.

```javascript
import assert from 'node:assert/strict'
import * as api from './github_footer.mjs'

const links = api.footer('4Raisan/YT-Duo')
assert.equal(links[1].url, 'https://github.com/4Raisan/YT-Duo/releases/latest')
assert.throws(() => api.footer('owner/..'))
console.log('Passed')
```

## Source

Adapted from [YT-Duo · native/src/main.rs line 2005](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/main.rs#L2005) by Rashen Anupama (4Raisan). Inventory T076 · [MIT license](../../LICENSE).
