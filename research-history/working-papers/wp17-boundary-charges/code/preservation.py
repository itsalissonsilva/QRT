"""Capture once, or verify, previous workspace research files without modifying them."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "research-history/audits"))
from historical_inputs import snapshot, archived_bytes
import argparse
from datetime import datetime, timezone
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = snapshot(exclude=('WP17_', 'WP-Final_', 'WP-X_', 'WPX2_'))
SKIP = {ROOT.name, ".git", ".codex", ".agents", ".aws", ".pytest_cache",
        "__pycache__", "node_modules", ".venv", "venv"}
SOURCE = ROOT / "original-request.txt"


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def inventory():
    result = {}
    def walk(folder):
        for p in sorted(folder.iterdir()):
            if p.is_symlink():
                continue
            if p.is_dir():
                if p.name not in SKIP and not p.name.startswith("WP-M"):
                    walk(p)
            elif p.is_file():
                result[p.relative_to(WORKSPACE).as_posix()] = {
                    "sha256": digest(p), "size_bytes": p.stat().st_size}
    walk(WORKSPACE)
    return result


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--capture", action="store_true")
    args = parser.parse_args()
    for name in ("data", "logs", "ledgers", "figures"):
        (ROOT/name).mkdir(parents=True, exist_ok=True)
    target = ROOT/"data"/"prior_research_manifest.json"
    if args.capture:
        if target.exists():
            raise RuntimeError("Preservation baseline already exists; refusing replacement.")
        files = inventory()
        manifest = {
            "captured_utc": datetime.now(timezone.utc).isoformat(),
            "stage": "WP17 mandate read; before research/model development or any prior-artifact modification",
            "workspace": str(WORKSPACE),
            "scope": "All regular workspace files except WP17, tool/VCS/environment caches, symlinks and independent WP-M directories.",
            "excluded_directory_names": sorted(SKIP),
            "file_count": len(files), "files": files}
        write(target, manifest)
        request = ROOT/"WP17_REQUEST.md"
        if request.exists():
            raise RuntimeError("Request copy already exists.")
        shutil.copyfile(SOURCE, request)
        write(ROOT/"data"/"request_provenance.json", {
            "original_attachment": str(SOURCE), "sha256": digest(SOURCE),
            "copy_sha256": digest(request), "size_bytes": SOURCE.stat().st_size})
        print(json.dumps({"captured_files": len(files),
                          "total_bytes": sum(x["size_bytes"] for x in files.values()),
                          "request_matches": digest(SOURCE)==digest(request)}))
    else:
        saved = json.loads(target.read_text(encoding="utf-8"))
        current = inventory()
        before = saved["files"]
        result = {"checked_utc": datetime.now(timezone.utc).isoformat(),
                  "baseline_sha256": digest(target),
                  "unchanged_count": sum(k in current and current[k]==v for k,v in before.items()),
                  "changed": [k for k,v in before.items() if k in current and current[k]!=v],
                  "missing": sorted(set(before)-set(current)),
                  "added_outside_wp17": sorted(set(current)-set(before))}
        result["all_previous_unchanged"] = not result["changed"] and not result["missing"]
        result["no_external_additions"] = not result["added_outside_wp17"]
        write(ROOT/"data"/"preservation_audit.json", result)
        print(json.dumps(result, indent=2))
        if not result["all_previous_unchanged"] or not result["no_external_additions"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
