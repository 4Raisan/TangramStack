---
name: graphify-repo
description: Use the Graphify CLI to understand a repository, trace callers and dependencies, or build or refresh a local code graph. Use for source-backed architecture questions and Graphify JSON queries. For a CodeWeb browser map or export conversion, use the CodeWeb workflow.
---

# Graphify Repo

Start at the requested repository or subproject. Check for `graphify-out/graph.json` and `GRAPH_REPORT.md` there. Set `GRAPHIFY_NO_AUTO_REFRESH=1` in the command environment before invoking Graphify. Newer versions can replace user-level skills even from a virtual environment. Check `graphify --version` and use that executable consistently.

## Answer from an existing graph

1. Match the question to actual node labels, IDs and source paths. Disambiguate duplicate names by path. Check the report for relevant communities. If the user supplied a separate Graphify JSON, append `--graph "path/to/file.json"` to each query.
2. Pick the smallest useful traversal. Replace the example terms below with names from the graph.

```sh
graphify query "build" --budget 1000
graphify explain "repo_manager_release_build"
graphify path "repo_manager_release_build" "zipfile"
```

Use `query` for a neighborhood, `explain` to separate incoming callers from outgoing dependencies, and `path` for a specific chain. Use `--undirected` only for connectivity and identify it as such. The budget is a hint. Narrow noisy searches by symbol or path.

3. Check key hops against the current files and tests. Report the chain with path and line evidence. Distinguish EXTRACTED, INFERRED and AMBIGUOUS. Static calls can miss dispatch or resolve only to a module. Note stale or missing coverage. A failed search alone cannot rule out a dependency.

If the CLI is unavailable, inspect the JSON nodes and links directly. If the graph is missing or stale during a read-only review, inspect source and state the limit. Do not rebuild as a side effect of a question.

## Build or refresh on request

Check the scope and existing outputs first. From the chosen source root run `graphify update .` for local static code extraction. This writes under `graphify-out/`. Check the result, node and link counts, warnings and one known source relationship. Respect a refused or shrinking rebuild and investigate before replacing an existing index.

The code update does not refresh semantic document links. Treat provider-backed extraction, hooks and background watchers as separate choices. Keep sensitive files out of scope and obtain approval before sending material to a provider.

## Switch views

For a visual follow-up use the generated `graph.html` when present. For CodeWeb use its converter on a copy of the graph. Query a converted CodeWeb export with `--graph` and keep it separate from the native index. It has no Graphify build history or computed communities.
