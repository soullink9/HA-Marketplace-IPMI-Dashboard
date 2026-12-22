"""Builds the release's zip of the dashboard, then checks it the way the Marketplace will read it.

Used by both release workflows and the test workflow:  python3 scripts/build_package.py
Writes build/ipmi-dashboard.zip, and exits non-zero if check_package.py finds a problem.

The zip holds exactly the files in dist/, with no folder around them: the Marketplace and Gitea Marketplace both unpack
a release attachment named after hacs.json's file name (ipmi-dashboard.js) straight into the dashboard's folder.
Files are added in a fixed order with a fixed date, so the same code always gives the same zip, byte for byte.
"""

from pathlib import Path
import shutil
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_package  # noqa: E402  (scripts/ is put on the path just above)

SOURCE = ROOT / "dist"
BUILD = ROOT / "build"
ZIP = "ipmi-dashboard.zip"
FIXED_DATE = (2020, 1, 1, 0, 0, 0)  # zip dates can't be earlier than 1980; any fixed date makes builds repeatable
EXTRA_COPIES = []  # other files published next to the zip, as (path in the repository, name in build/)


def build():
    """Write build/ipmi-dashboard.zip (and copy any other release files next to it); return the zip's path."""
    BUILD.mkdir(exist_ok=True)
    zip_path = BUILD / ZIP
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as archive:
        for name in sorted(check_package.repository_files()):
            info = ZipInfo(name, FIXED_DATE)
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16  # an ordinary readable file, whatever the checkout's permissions
            archive.writestr(info, (SOURCE / name).read_bytes())
    for source, name in EXTRA_COPIES:
        shutil.copyfile(ROOT / source, BUILD / name)
    return zip_path


def main():
    """Build, check, and report."""
    zip_path = build()
    problems = check_package.problems_in(zip_path)
    if problems:
        sys.exit(f"{zip_path.name} isn't fit to publish:\n  " + "\n  ".join(problems))
    print(f"{zip_path.relative_to(ROOT)}: built and checked")


if __name__ == "__main__":
    main()
