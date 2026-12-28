<h1><img src="assets/banner.svg" width="100%" alt="Graphify Repo"></h1>

Ask which functions call a method, how two modules connect or where to start reading. [Graphify Repo](SKILL.md) uses an existing local graph first and checks the answer against the checkout.

## Install

Copy the `graphify-repo` folder into your project's `.agents/skills/` directory and start a fresh Codex session. If you need the CLI, [Graphify](https://github.com/Graphify-Labs/graphify/releases/tag/v0.9.131) provides it through the `graphifyy` package. With [uv](https://docs.astral.sh/uv/) you can install it using `uv tool install graphifyy==0.9.131`.

Graphify 0.9.131 can refresh installed skills across multiple apps. To keep them unchanged, set `GRAPHIFY_NO_AUTO_REFRESH=1` in the shell before running the CLI. Use `set "GRAPHIFY_NO_AUTO_REFRESH=1"` in Windows Command Prompt or `export GRAPHIFY_NO_AUTO_REFRESH=1` in a POSIX shell. Check the version with `graphify --version`.

This is a focused TangramStack skill for the upstream CLI. It can coexist with the full `$graphify` skill, which also covers documents, media and semantic extraction. The CLI remains a separate Apache-2.0 dependency.

## Try a dependency trace

Copy [repo_manager_release.py](../../tools/repo_manager_release.py) into an empty practice folder. Run these commands there. The first creates a local index without executing the copied script.

```sh
graphify update .
graphify explain repo_manager_release_build
graphify path repo_manager_release_build zipfile
```

With Graphify 0.9.99 and 0.9.131 the practice index contained 12 nodes and 19 links. The path was one hop. The first call to `zipfile.ZipFile` is on line 52 in the [tested revision](https://github.com/4Raisan/TangramStack/blob/09aa7be7b5b8bc7e6ff75aa8232eb187b8c14bc4/tools/repo_manager_release.py#L52).

In a project with a graph, try asking Codex directly.

```text
$graphify-repo What calls build(), and where does it open a ZIP?
Check both ends against the source. Keep the review read-only.
```

## How it works

```mermaid
flowchart LR
  S[Source files] -->|Requested update| G[Local Graphify index]
  Q[Question] --> C[Graphify CLI]
  G --> C
  C --> V[Check source lines]
  S --> V
  V --> A[Answer with evidence]
```

The [skill](SKILL.md) uses `query` for a neighborhood, `explain` for incoming and outgoing connections and `path` for a chain. To explore the same index visually, open the generated HTML or [convert the graph for CodeWeb](../codeweb/README.md#exchange-graphs).

## Limits

Static extraction can miss runtime dispatch. A stale graph may refer to renamed files. The code update writes under `graphify-out/` and does not refresh semantic links in documents. Generated graphs can expose paths and project details. Keep them local unless they have been reviewed for sharing.
