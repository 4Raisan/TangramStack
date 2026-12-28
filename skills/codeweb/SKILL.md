---
name: codeweb
description: Map a source folder in CodeWeb, inspect dependencies and routes visually, export graph data or views, and convert between CodeWeb and Graphify JSON. Use for an interactive codebase map or graph interchange.
---

# CodeWeb

Choose the input before opening the map. Use the [standalone CodeWeb 0.2.3 release](https://github.com/4Raisan/CodeWeb/releases/tag/v0.2.3) for local work. It runs in a browser and checks GitHub for updates when online. Keep private projects and exports local.

- **Source folder** — Use **Open project → Project folder** on the intended source root. Exclude secrets, vendor trees and graph exports. CodeWeb can select a graph JSON inside a folder instead of parsing its source. Check coverage and skipped files.
- **CodeWeb graph** — Use **Open project → JSON file** on a `codeweb/1` document with `nodes` and `edges`. A saved view restores settings against a matching graph. Load the graph first.
- **Graphify graph** — Convert `nodes` and `links` first. Direct import into 0.2.3 can silently show zero connections.

## Exchange graphs

Resolve [scripts/convert_graph.py](scripts/convert_graph.py) relative to this skill. Use Python 3.10+ with the standard library. Choose one direction and a fresh destination outside the source tree.

```sh
python scripts/convert_graph.py codeweb graphify-out/graph.json map.json
python scripts/convert_graph.py graphify codeweb-export.json query.json
```

Compare the printed counts with the original and the receiving tool. Check one known edge and its evidence. For the second command, set `GRAPHIFY_NO_AUTO_REFRESH=1` in the command environment to prevent skill updates, then use `graphify explain "node-id" --graph query.json` with an actual ID. Leave the native index intact. Conversion preserves endpoint order but cannot establish call direction on an undirected graph. Keep the originals for layout, clustering, diagnostics and richer metadata.

## Explore and deliver

Search for a file, route or symbol. Select it in **Nodes**, inspect incoming and outgoing evidence and use **Show neighbors** to narrow the map. If an edge looks missing, clear filters and select **All relationships** under **Map detail**. Use **Fit** to recover the viewport.

Verify a representative connection against source and distinguish observed, inferred, ambiguous and unresolved links. For imported Graphify data check the status in the evidence. CodeWeb can display 0% when an inferred score is missing. Treat an absent score as unknown.

Export **Graph data · JSON** for reuse, **View · JSON** for display settings or **Diagram · SVG** for a static image. Return the requested artifact with the source scope, counts, one concrete finding and any evidence or coverage gaps. For large projects start with a subdirectory or neighborhood. If browser access is unavailable, identify which visual checks remain unverified.
