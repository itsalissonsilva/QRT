"""Check local links, Python sources, result files and ZIP integrity without writing outputs."""
import ast
import json
import posixpath
from pathlib import Path
import re
from urllib.parse import unquote
import zipfile

ROOT = Path(__file__).resolve().parents[2]


def main():
    paths = {path.relative_to(ROOT).as_posix() for path in ROOT.rglob("*")
             if not set(path.parts).intersection({".git", ".pytest_cache", "tectonic-cache", "__pycache__"})}
    errors = []
    counts = dict(links=0, python=0, json=0, archives=0)
    for name in sorted(paths):
        path = ROOT / name
        if path.suffix == ".md":
            text = path.read_text(encoding="utf-8-sig")
            for match in re.finditer(r'\]\(([^)\n]+)\)', text):
                href = unquote(match.group(1).split("#")[0].strip("<>"))
                if not href or href.startswith(("http:", "https:", "mailto:")):
                    continue
                # Only check file and directory paths here, since formulas can contain ](.
                if "/" not in href and "." not in href and href not in paths:
                    continue
                counts["links"] += 1
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), href))
                if target != "." and target not in paths:
                    errors.append(f"{name} -> {href}")
        elif path.suffix == ".py":
            ast.parse(path.read_text(encoding="utf-8-sig"), filename=name)
            counts["python"] += 1
        elif path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8-sig"))
            counts["json"] += 1
        elif path.suffix == ".zip":
            with zipfile.ZipFile(path) as package:
                bad = package.testzip()
                if bad:
                    errors.append(f"{name} -> {bad}")
            counts["archives"] += 1
    print(counts)
    if errors:
        raise SystemExit("\n".join(errors))


if __name__ == "__main__":
    main()
