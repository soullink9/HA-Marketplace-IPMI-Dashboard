"""Checks the release's zip the way the Marketplace will read it, so a zip that wouldn't install never gets published.

Used by build_package.py (so every build checks its zip):  python3 scripts/check_package.py build/ipmi-dashboard.zip

1. it's a zip that opens, and every file in it is intact;
2. every file is at its top, with no folders, absolute paths or "..", so nothing lands outside the dashboard's folder;
3. it holds the module hacs.json names, the same as the repository's, so the zip is the build it claims to be;
4. it holds exactly dist/'s files: the module loads its helpers and the server drawing from next to itself, so a
   missing one breaks the dashboard.

Exits non-zero, with every problem found, when the zip isn't fit to publish.
"""

import json
from pathlib import Path
import sys
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dist"


def repository_files():
    """The dashboard's files in the repository, as they're named in the zip."""
    return {path.name for path in SOURCE.iterdir() if path.is_file()}


def problems_in(zip_path):
    """Everything about the zip that would stop it installing, or make it a different build (empty: it's fine)."""
    module = json.loads((ROOT / "hacs.json").read_text())["filename"]
    try:
        archive = ZipFile(zip_path)
    except (OSError, BadZipFile) as error:
        return [f"not a zip that opens: {error}"]
    with archive:
        broken = archive.testzip()
        if broken:
            return [f"damaged file in the zip: {broken}"]
        names = set(archive.namelist())
        expected = repository_files()
        problems = [f"not at the top of the zip: {name}" for name in sorted(names) if "/" in name or "\\" in name]
        problems += [f"missing {name} (it's in dist/)" for name in sorted(expected - names)]
        problems += [f"not one of the dashboard's files: {name}" for name in sorted(names - expected)]
        if module not in names:
            problems.append(f"no {module}, the file hacs.json names")
        elif archive.read(module) != (SOURCE / module).read_bytes():
            problems.append(f"{module} isn't the repository's: rebuild the zip")
        return problems


def main():
    """Check the zip named on the command line and report."""
    zip_path = sys.argv[1] if len(sys.argv) > 1 else "build/ipmi-dashboard.zip"
    problems = problems_in(zip_path)
    if problems:
        sys.exit(f"{zip_path} won't install:\n  " + "\n  ".join(problems))
    print(f"{zip_path}: installs as a dashboard resource")


if __name__ == "__main__":
    main()
