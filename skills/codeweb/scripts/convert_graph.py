"""Convert Graphify and CodeWeb graph exports locally, without modifying the input."""

import argparse
import json
from pathlib import Path
import re


def location(record):
    result = {}
    if record.get("source_file"):
        result["path"] = record["source_file"]
    if record.get("revision"):
        result["revision"] = record["revision"]
    raw = str(record.get("source_location") or "")
    match = re.fullmatch(r"L?([1-9]\d*)(?:-L?([1-9]\d*))?", raw)
    if match:
        result["startLine"] = int(match[1])
        if match[2]:
            result["endLine"] = int(match[2])
    elif raw:
        result["range"] = raw
    return result


def origin(source):
    result = {}
    if source.get("path"):
        result["source_file"] = source["path"]
    if source.get("revision"):
        result["revision"] = source["revision"]
    if source.get("startLine"):
        line = f"L{source['startLine']}"
        if source.get("endLine") and source["endLine"] != source["startLine"]:
            line += f"-L{source['endLine']}"
        result["source_location"] = line
    elif source.get("range"):
        result["source_location"] = source["range"]
    return result


def codeweb_node(node):
    kind = "function" if node.get("_callable") else node.get("file_type", "unknown")
    return {
        "id": node["id"], "label": node.get("label") or node["id"], "kind": kind,
        "group": node.get("community_name") or str(node.get("community", "ungrouped")),
        "source": location(node),
        "metadata": {"location": node.get("source_location"), "origin": node.get("_origin")},
    }


def codeweb_edge(edge, index):
    status = edge.get("confidence") or "AMBIGUOUS"
    kind = edge.get("relation") or "related"
    item = {
        "id": f"graphify:{index}", "source": edge["source"], "target": edge["target"],
        "kind": kind, "label": f"{kind} [{status}]", "inferred": status != "EXTRACTED",
        "evidence": {**location(edge), "extractor": f"{edge.get('_origin') or 'Graphify'} [{status}]"},
        "metadata": {"graphifyConfidence": status, "context": edge.get("context"),
                     "graphifyOrigin": edge.get("_origin") or "Graphify"},
    }
    if edge.get("confidence_score") is not None:
        item["confidence"] = edge["confidence_score"]
    return item


def graphify_node(node):
    return {
        "id": node["id"], "label": node.get("label") or node["id"],
        "file_type": node.get("kind", "unknown"),
        **origin(node.get("source") or {"path": node.get("file")}),
    }


def graphify_edge(edge):
    evidence = edge.get("evidence") or {}
    status = "AMBIGUOUS"
    if edge.get("inferred") is True:
        status = "INFERRED"
    elif edge.get("inferred") is False:
        status = "EXTRACTED"
    if edge.get("resolution") == "unresolved" or (
        edge.get("metadata", {}).get("graphifyConfidence") == "AMBIGUOUS"
    ):
        status = "AMBIGUOUS"
    item = {
        "source": edge["source"], "target": edge["target"],
        "relation": edge.get("kind") or "related", "confidence": status,
        "_origin": edge.get("metadata", {}).get("graphifyOrigin") or evidence.get("extractor") or "CodeWeb",
        **origin(evidence),
    }
    if edge.get("confidence") is not None:
        item["confidence_score"] = edge["confidence"]
    return item


def convert(data, target):
    to_web = target == "codeweb"
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list):
        raise ValueError("Expected a graph export with nodes. Saved views are unsupported.")
    nodes = data["nodes"]
    edges = data.get("links" if to_web else "edges")
    if not isinstance(edges, list) or (not to_web and data.get("schemaVersion") != "codeweb/1"):
        raise ValueError("Expected Graphify nodes/links." if to_web else "Expected a codeweb/1 graph.")
    if data.get("hyperedges"):
        raise ValueError("CodeWeb cannot represent hyperedges. Choose a pairwise subgraph.")
    if to_web and (len(nodes) > 10000 or len(edges) > 30000):
        raise ValueError("Exceeds CodeWeb import limits. Choose a smaller subgraph.")

    ids = set()
    for node in nodes:
        key = node["id"]
        if not isinstance(key, str) or not key or key.strip() != key or not key.isprintable():
            raise ValueError("Expected printable, nonempty string node IDs without outer spaces.")
        if key in ids or len(key.encode("utf-16-le")) > 1000:
            raise ValueError("Duplicate node ID or ID exceeds CodeWeb's 500 character limit.")
        ids.add(key)
    for edge in edges:
        if edge["source"] not in ids or edge["target"] not in ids:
            raise ValueError("Edge references a missing node.")
        score = edge.get("confidence_score" if to_web else "confidence")
        if score is not None and (type(score) not in (int, float) or not 0 <= score <= 1):
            raise ValueError("Expected a confidence score between 0 and 1.")

    if to_web:
        return {
            "schemaVersion": "codeweb/1", "name": "Graphify",
            "extractor": {"name": "Graphify", "mode": "import"},
            "nodes": [codeweb_node(node) for node in nodes],
            "edges": [codeweb_edge(edge, i) for i, edge in enumerate(edges)],
        }
    return {
        "directed": True, "multigraph": True, "graph": {"source": "CodeWeb"},
        "nodes": [graphify_node(node) for node in nodes],
        "links": [graphify_edge(edge) for edge in edges],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=["codeweb", "graphify"])
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.source.read_text(encoding="utf-8-sig"))
        result = convert(data, args.target)
        payload = json.dumps(result, ensure_ascii=False, allow_nan=False).encode("utf-8")
        if args.target == "codeweb" and len(payload) > 40 * 1024 * 1024:
            raise ValueError("Exceeds CodeWeb's 40 MiB import limit. Choose a smaller subgraph.")
        with args.output.open("xb") as output:
            output.write(payload)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
        parser.error(str(error))
    edges = result["edges" if args.target == "codeweb" else "links"]
    print(f"{len(result['nodes'])} nodes, {len(edges)} edges written to {args.output}")


if __name__ == "__main__":
    main()
