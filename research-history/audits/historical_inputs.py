"""Read earlier research inputs in a temporary directory for the preservation audits."""
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

PACKAGE = Path(__file__).resolve().parents[2] / "archive/verification-records/historical-inputs.zip"
_workspace = TemporaryDirectory(prefix="qrt-history-")


@lru_cache(maxsize=None)
def snapshot(*prefixes, exclude=()):
    """Restore archived inputs as data. Exclude packages written after the audit."""
    folder = Path(_workspace.name) / str(snapshot.cache_info().misses)
    folder.mkdir()
    with ZipFile(PACKAGE) as archive:
        for item in archive.infolist():
            name = item.filename
            if prefixes and not name.startswith(prefixes):
                continue
            if exclude and name.startswith(exclude):
                continue
            if not (folder / name).resolve().is_relative_to(folder.resolve()):
                raise ValueError(name)
            archive.extract(item, folder)
    return folder


def archived_bytes(name):
    with ZipFile(PACKAGE) as archive:
        return archive.read(name.replace("\\", "/"))
