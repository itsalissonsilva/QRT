"""Build, normalize, verify and zip the single-file submission source (author name only, no affiliation).

Steps:
  1. copy the manuscript sources to a temporary folder and replace the author block by the name alone,
  2. compile there with Tectonic to obtain the bibliography (.bbl) and a reference PDF,
  3. flatten every \\input and inline the bibliography into one self-contained .tex,
     dropping full-line % comments (all of them are drafting notes inside TikZ figures),
  4. strip trailing whitespace and normalize blank lines in the flattened source,
  5. compile the single file alone in a clean folder and check the PDF,
  6. build the title-only edition from the same single file,
  7. zip the single .tex and verify the archive byte for byte.

Usage: python -X utf8 code/package_submission.py
Sends nothing anywhere.
"""
from pathlib import Path
import argparse
import hashlib
import re
import shutil
import site
import subprocess
import sys
import tempfile
import zipfile

sys.path.append(site.getusersitepackages())
import pymupdf  # noqa: E402

root = Path(__file__).resolve().parents[1]

name = "QRT_geometry_of_relationships"
upload_dir = root / "submission"
archive = root / "qrt_manuscript.zip"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--only-cached", action="store_true", help="Build from a populated Tectonic cache offline")
args = parser.parse_args()

AUTHOR_FULL = ("\\author{A.~M.~Silva\\\\[4pt]\n"
               "\\small Instituto de F\\'isica, Universidade de S\\~ao Paulo, Rua do Mat\\~ao, 1371, Cidade Universit\\'aria,\\\\\n"
               "\\small 05508-090, S\\~ao Paulo, SP, Brazil}")
AUTHOR_NAME = "\\author{A.~M.~Silva}"
BIB_CALL = "\\bibliographystyle{plainnat}\n\\bibliography{references}"


def tectonic(folder: Path, tex: str) -> None:
    options = ["--only-cached"] if args.only_cached else []
    run = subprocess.run(["tectonic", "-X", "compile", *options, "--keep-intermediates", "--keep-logs", tex],
                         cwd=folder, capture_output=True, text=True)
    if run.returncode != 0:
        raise SystemExit(run.stdout + run.stderr)
    log = (folder / tex).with_suffix(".log").read_text(encoding="utf-8", errors="replace")
    overfull = [line for line in log.splitlines() if "Overfull" in line]
    assert not overfull, "\n".join(overfull)
    assert not re.search(r"undefined", log, re.I), "undefined reference or citation"


def flatten(path: Path, base: Path) -> str:
    out = []
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = re.fullmatch(r"\s*\\input\{([^}]+)\}\s*", line)
        if m:
            target = base / m.group(1)
            if target.suffix != ".tex":
                target = target.with_suffix(".tex")
            out.append(flatten(target, base).rstrip("\n"))
        elif re.match(r"\s*%", line):
            continue
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def page_texts(pdf: Path) -> list[str]:
    with pymupdf.open(pdf) as doc:
        return [p.get_text() for p in doc]


def copy_submission(pdf: Path, stem: str) -> None:
    for k in range(1, 6):
        suffix = "" if k == 1 else f"_{k}"
        target = root / "build" / f"{stem}{suffix}.pdf"
        try:
            shutil.copy2(pdf, target)
        except PermissionError:
            continue
        print("PDF copied to", target.relative_to(root))
        return
    raise SystemExit(f"Every candidate PDF name for {stem} is locked")


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    multi = tmp / "multi"
    multi.mkdir()
    for d in ("sections", "appendices", "figures"):
        shutil.copytree(root / d, multi / d)
    shutil.copy2(root / "references.bib", multi)
    main = (root / f"{name}.tex").read_text(encoding="utf-8")
    assert main.count(AUTHOR_FULL) == 1, "author block not found"
    (multi / f"{name}.tex").write_text(main.replace(AUTHOR_FULL, AUTHOR_NAME), encoding="utf-8", newline="\n")
    tectonic(multi, f"{name}.tex")

    flat = flatten(multi / f"{name}.tex", multi)
    assert flat.count(BIB_CALL) == 1, "bibliography call not found"
    bbl = (multi / f"{name}.bbl").read_text(encoding="utf-8")
    flat = flat.replace(BIB_CALL, bbl.strip("\n"))
    assert "\\input{" not in flat and "\\bibliography{" not in flat

    upload_dir.mkdir(exist_ok=True)
    for old in upload_dir.iterdir():
        assert old.name == f"{name}.tex", f"unexpected file in {upload_dir}: {old.name}"
    src = upload_dir / f"{name}.tex"
    flat = "\n".join(line.rstrip() for line in flat.splitlines())
    flat = re.sub(r"\n{3,}", "\n\n", flat).rstrip() + "\n"
    src.write_text(flat, encoding="utf-8", newline="\n")
    assert sorted(p.name for p in upload_dir.iterdir()) == [f"{name}.tex"]

    single = tmp / "single"
    single.mkdir()
    shutil.copy2(src, single)
    tectonic(single, f"{name}.tex")
    pdf = single / f"{name}.pdf"

    pages = page_texts(pdf)
    text = "".join(pages)
    assert "\ufffd" not in text and "??" not in text
    assert ";" not in text, "semicolon in PDF"
    assert "A. M. Silva" in text and "Instituto" not in text and "Paulo" not in text
    assert pages == page_texts(multi / f"{name}.pdf"), "single-file PDF differs from the multi-file build"
    with pymupdf.open(pdf) as doc:
        fonts = {f[0] for p in doc for f in p.get_fonts(full=True)}
        for xref in fonts:
            assert doc.extract_font(xref)[3], "font not embedded"
        print(f"PDF: {len(doc)} pages, {len(fonts)} fonts embedded, text identical to the multi-file build")

    title_only = tmp / "title_only"
    title_only.mkdir()
    (title_only / src.name).write_text("\\def\\QRTomitSubtitle{}\n" + flat, encoding="utf-8", newline="\n")
    tectonic(title_only, src.name)
    title_only_pdf = title_only / pdf.name
    for edition, expected in (
        (pdf, "Quantum Relational Theory: The Geometry of Quantum Relationships"),
        (title_only_pdf, "Quantum Relational Theory"),
    ):
        with pymupdf.open(edition) as doc:
            assert doc.metadata["title"] == expected, "incorrect PDF title"
            printed = " ".join(doc[0].get_text().split("A. M. Silva", 1)[0].split())
            assert printed == expected, f"unexpected printed title: {printed}"
    copy_submission(pdf, f"{name}_submission")
    copy_submission(title_only_pdf, "QRT_submission_without_subtitle")

with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.write(src, src.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert z.namelist() == [src.name]
    assert z.read(src.name) == src.read_bytes()
print(f"Verified {archive.name}: 1 file, {archive.stat().st_size} bytes")
print("Source SHA256", hashlib.sha256(src.read_bytes()).hexdigest())
abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", main, re.S).group(1)
abstract = " ".join(abstract.split()).replace(r"\%", "%")
metadata = ("Title (one line):\nQuantum Relational Theory: The Geometry of Quantum Relationships\n\n"
            f"Authors:\nA. M. Silva\n\nAbstract ({len(abstract)} characters):\n{abstract}\n")
(root / "build" / "arxiv_metadata.txt").write_text(metadata, encoding="utf-8", newline="\n")
