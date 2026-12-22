"""The dashboard's files load nothing from the internet and send nothing anywhere, and the docs follow the project's
rules. Reads the source."""

from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SCRIPT = (DIST / "ipmi-dashboard.js").read_text()
HELPERS = (DIST / "ipmi-helpers.js").read_text()


def test_files():
    """Exactly these files: everything in dist/ is installed."""
    assert sorted(path.name for path in DIST.iterdir()) == ["ipmi-dashboard.js", "ipmi-helpers.js", "server.svg"]


def test_nothing_from_other_sites():
    """No address on another site, and no way of sending anything there."""
    for path in DIST.iterdir():
        # The SVG namespace is a name, not something a browser fetches
        urls = [
            url
            for url in re.findall(r"(?:https?:)?//[\w.-]+\.[a-z]{2,}[^\s\"'`)]*", path.read_text())
            if "www.w3.org/2000/svg" not in url
        ]
        assert not urls, f"{path.name}: no addresses on other sites ({urls})"
    for name, code in (("ipmi-dashboard.js", SCRIPT), ("ipmi-helpers.js", HELPERS)):
        for needle in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket(", "<script", "@import"):
            assert needle not in code, f"{name}: doesn't use {needle}"
    # The only module it loads is its own helpers, from the same folder
    assert re.findall(r"import\(`([^`$]*)", SCRIPT) == ["./ipmi-helpers.js"]
    assert "import(" not in HELPERS


def test_works_from_any_folder():
    """Each marketplace installs to its own folder, so no file is asked for by an absolute path."""
    assert 'new URL("./server.svg", import.meta.url)' in SCRIPT
    for folder in ("/local/", "/hacsfiles/", "/gitea_marketplace_files/", "/ipmi_dashboard"):
        assert folder not in SCRIPT, folder


def test_redraws_and_phones():
    """Two bugs that must not come back."""
    # A redraw updates the cards in place; rebuilding them restarts the history charts and reloads every icon
    assert "shadowRoot.innerHTML =" not in SCRIPT, "redraws update in place"
    assert "morphChildren(this.shadowRoot" in SCRIPT, "redraws go through morphChildren"
    # On a phone, a grid column must be able to shrink below its content, or a history graph drawn wider (before the
    # phone turned, say) keeps the column too wide and is cut off at the screen's edge
    assert "grid-template-columns: minmax(0, 1fr); }" in SCRIPT, ".grid's column can shrink"
    assert ".grid > *, .chart-card { min-width: 0; }" in SCRIPT, "grid items can shrink"
    assert "minmax(260px" not in SCRIPT.split(".apphead {")[0], "no fixed-width tiles inline"


def test_brand_icon():
    """The icon is there at both sizes, as a PNG small enough for Gitea Marketplace (512 KB)."""
    for name, size in (("icon.png", 256), ("icon@2x.png", 512)):
        data = (ROOT / "brand" / name).read_bytes()
        assert data.startswith(b"\x89PNG\r\n\x1a\n"), f"{name} is a PNG"
        assert struct.unpack(">II", data[16:24]) == (size, size), f"{name} is {size} x {size}"
        assert len(data) <= 512 * 1024, name


def test_docs():
    """Every page in docs/ is linked from the README, every link leads somewhere, and only the README's badge is remote."""
    readme = (ROOT / "README.md").read_text()
    for page in (ROOT / "docs").glob("*.md"):
        assert f"docs/{page.name}" in readme, f"README links {page.name}"
    for page in [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]:
        text = page.read_text()
        for target in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", text):
            assert (page.parent / target).exists(), f"{page.name}: {target} exists"
        remote = re.findall(r"!\[[^\]]*\]\((https?://[^)]+)\)", text)
        assert all(url.startswith("https://my.home-assistant.io/badges/") for url in remote), f"{page.name}: {remote}"
