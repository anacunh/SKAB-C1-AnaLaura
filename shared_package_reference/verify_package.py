from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

manifest = json.loads(
    (ROOT / "PACKAGE_MANIFEST.json").read_text(
        encoding="utf-8"
    )
)

for relative_path, metadata in manifest["files"].items():

    path = ROOT / relative_path

    assert path.is_file(), relative_path
    assert path.stat().st_size == metadata["size_bytes"]
    assert digest(path) == metadata["sha256"], relative_path

partition_path = (
    ROOT / "02_Protocol" / "SKAB_V1_partition_lock.json"
)

metric_path = (
    ROOT / "03_Evaluation" / "SKAB_V1_metric_lock.json"
)

partition = json.loads(
    partition_path.read_text(encoding="utf-8")
)

metrics = json.loads(
    metric_path.read_text(encoding="utf-8")
)

assert metrics["partition_lock_sha256"] == digest(
    partition_path
)

for folder, lock in [
    ("02_Protocol", partition),
    ("03_Evaluation", metrics)
]:

    for filename, expected_hash in lock["products"].items():

        assert digest(
            ROOT / folder / filename
        ) == expected_hash

print("[OK] Package integrity verified.")
print("[OK] Frozen partitions and metrics verified.")
print("Files verified:", len(manifest["files"]))
