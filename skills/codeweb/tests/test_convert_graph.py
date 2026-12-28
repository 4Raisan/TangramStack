import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.convert_graph import convert


def graph():
    return {
        "nodes": [{"id": "a", "source_file": "a.py", "source_location": "L12-L19"},
                  {"id": "b"}],
        "links": [
            {"source": "a", "target": "b", "relation": "calls", "confidence": status,
             "confidence_score": score, "source_file": "a.py", "source_location": "L14"}
            for status, score in [("EXTRACTED", 1), ("INFERRED", 0.6), ("AMBIGUOUS", 0)]
        ],
    }


class ConvertTests(unittest.TestCase):
    def test_parallel_edges_and_evidence(self):
        original = graph()
        web = convert(original, "codeweb")
        self.assertEqual([e["inferred"] for e in web["edges"]], [False, True, True])
        self.assertEqual(len({e["id"] for e in web["edges"]}), 3)
        self.assertEqual(web["nodes"][0]["source"]["endLine"], 19)
        back = convert(web, "graphify")
        self.assertEqual(back["nodes"][0]["source_location"], "L12-L19")
        for link, result in zip(original["links"], back["links"], strict=True):
            self.assertEqual(link, {key: result[key] for key in link})

    def test_unresolved_import_is_ambiguous(self):
        web = {"schemaVersion": "codeweb/1", "nodes": [{"id": "a"}, {"id": "b"}],
               "edges": [{"source": "b", "target": "a", "kind": "IMPORTS",
                          "resolution": "unresolved", "inferred": True}]}
        link = convert(web, "graphify")["links"][0]
        self.assertEqual(link["confidence"], "AMBIGUOUS")
        self.assertNotIn("confidence_score", link)

    def test_reject_lossy_or_wrong_inputs(self):
        for changes in [{"nodes": [{"id": "a"}, {"id": "a"}]}, {"nodes": [{"id": "a"}]},
                        {"hyperedges": [{"nodes": ["a", "b"]}]}, {"links": None},
                        {"nodes": [{"id": "a" * 501}]}, {"links": [{}] * 30001}]:
            with self.subTest(fields=list(changes)), self.assertRaises(ValueError):
                convert(graph() | changes, "codeweb")
        with self.assertRaises(ValueError):
            convert({"type": "codeweb-view", "view": {}}, "graphify")

    def test_existing_output_is_untouched(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "original graph.json"
            payload = json.dumps(graph())
            path.write_text(payload, encoding="utf-8")
            script = Path(__file__).resolve().parents[1] / "scripts" / "convert_graph.py"
            result = subprocess.run([sys.executable, script, "codeweb", path, path], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(path.read_text(encoding="utf-8"), payload)


if __name__ == "__main__":
    unittest.main()
