<h1><img src="assets/banner.svg" width="100%" alt="CodeWeb"></h1>

Explore a source folder in the browser, inspect the evidence behind a connection and save a graph you can query later. This [Codex skill](SKILL.md) works with [Rashen Anupama’s CodeWeb](https://github.com/4Raisan/CodeWeb/tree/7c740b837f4bf176f8862b48576072c0d080e9e3) and includes a [two-way JSON converter](scripts/convert_graph.py).

## Install and explore

1. Copy the `codeweb` folder into your project's `.agents/skills/` and start a fresh Codex session.
2. Download **CodeWeb.html** from [CodeWeb 0.2.3](https://github.com/4Raisan/CodeWeb/releases/tag/v0.2.3) and open it in a browser. The MIT-licensed app runs locally. It checks GitHub for updates when online.
3. Choose **Open project → Project folder** for source files. For a quick example, save the [sample graph](https://raw.githubusercontent.com/4Raisan/CodeWeb/7c740b837f4bf176f8862b48576072c0d080e9e3/docs/sample-graph.json) as `sample-graph.json` and choose **Open project → JSON file** instead.

```text
$codeweb Open sample-graph.json, find src/app.ts and show which
route file it imports. Check the evidence and export the graph data.
```

Expect 8 nodes and 7 edges in the sample. The inspector shows an import of `src/routes/users.ts` from `src/app.ts` at line 1. **Show neighbors** narrows the view. **Fit** brings the visible nodes back on screen.

## Exchange graphs

```mermaid
flowchart LR
  S[Source folder] -->|Browser parser| C[CodeWeb graph]
  C -->|Graph data JSON| P[Local converter]
  P -->|codeweb/1| C
  G[Graphify JSON] -->|nodes and links| P
  P -->|Separate query file| Q[Graphify CLI]
```

Use Python 3.10+ with no extra packages. Run the following from the skill folder with your own file paths. Each output must be a new file.

**Graphify to CodeWeb** — CodeWeb 0.2.3 looks for `edges`. Opening raw Graphify `links` can leave you with disconnected nodes.

```sh
python scripts/convert_graph.py codeweb graphify-out/graph.json map.json
```

Open `map.json` through **Open project → JSON file**. The [Graphify practice example](../graphify-repo/README.md#try-a-dependency-trace) showed 12 nodes and 19 edges after conversion. Direct import showed 12 nodes and zero edges.

**CodeWeb to Graphify** — Choose **Graph data · JSON** in CodeWeb, or use the sample above. With the [Graphify CLI](../graphify-repo/README.md#install) installed, run the following commands.

```sh
python scripts/convert_graph.py graphify sample-graph.json query.json
graphify path "file:src/app.ts" "file:src/routes/users.ts" --graph query.json
```

Expect a one-hop `IMPORTS` path. You can also pass `--graph query.json` to `graphify query` or `graphify explain`.

## Limits

- The converter carries node IDs, ordered endpoints, relationship types, primary source lines and confidence data. Keep the original for additional call sites (`also_seen`), clustering, layout and diagnostics. Saved views and hyperedges are unsupported. An endpoint order alone cannot prove direction.
- The converter rejects graphs over CodeWeb’s 10,000-node, 30,000-edge or 40 MiB import limits. For source folders the app scans up to 5,000 files, 2 MiB each and 40 MiB total. Start with a smaller folder when needed and keep graph exports outside it.
- Static analysis can miss dynamic links. Inspect inferred and ambiguous evidence before relying on a relationship. A missing score can appear as 0% in the inspector.

Run `python -m unittest discover -s tests` from this folder to check [conversion and file protection](tests/test_convert_graph.py).
