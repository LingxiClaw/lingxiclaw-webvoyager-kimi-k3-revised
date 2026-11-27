"""Verify public file hashes, task identities, evaluated prompts and aggregate outcomes."""
import hashlib
import json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent

def read(path):
    return json.loads(path.read_bytes())

for entry in read(root / "evidence-lineage.json"):
    with (root / entry["path"]).open("rb") as handle:
        assert hashlib.file_digest(handle, "sha256").hexdigest() == entry["public_sha256"], entry["path"]

dataset = {row["id"]: row for row in read(root / "datasets/evaluated-615.json")}
rows = read(root / "task-results.json")
counts = Counter()
assert len(dataset) == len(rows) == len({row["task_id"] for row in rows}) == 615
for row in rows:
    evidence = root / row["folder"]
    run = read(evidence / "run.json")
    judge = read(evidence / "judge.json")
    task_id = row["task_id"]
    assert task_id == run["task"]["id"] == judge["task_id"]
    assert all(run["task"][key].strip() == value.strip() for key, value in dataset[task_id].items())
    outcome = judge["decision"]["verdict"] if run["status"] == "completed" and judge["status"] == "completed" else "run_error"
    assert outcome == row["category"]
    counts[outcome] += 1
assert counts == read(root / "summary.json")["counts"]
print(f"Verified {counts['success']}/{len(rows)} successes across all {len(dataset)} task IDs.")
