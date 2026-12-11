"""Verify portfolio documentation and versioned visual assets without network access."""
from hashlib import sha256
from pathlib import Path
import json
import re
import struct
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "assets" / "brand"


def check():
    records = json.loads((BRAND / "manifest.json").read_text(encoding="utf-8"))
    names = set()
    for record in records:
        name = record["file"]
        assert Path(name).name == name and name not in names, name
        names.add(name)
        data = (BRAND / name).read_bytes()
        assert len(data) == record["bytes"], f"Size mismatch: {name}"
        assert sha256(data).hexdigest() == record["sha256"], f"Hash mismatch: {name}"
        assert data[:8] == b"\x89PNG\r\n\x1a\n", f"Not PNG: {name}"
        dimensions = struct.unpack(">II", data[16:24])
        assert dimensions == (1280, 260 if name == "profile-banner.png" else 640), name
        assert len(data) < 1_000_000, name
    assert names == {p.name for p in BRAND.glob("*.png")}, "Untracked branding image"
    local = external = 0
    for doc in (ROOT / "README.md", ROOT / "demos" / "README.md", ROOT / "contributions" / "README.md", BRAND / "README.md"):
        contents = doc.read_text(encoding="utf-8")
        for destination in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", contents):
            url = urlsplit(destination)
            if url.scheme:
                assert url.scheme == "https", destination
                external += 1
            elif url.path:
                target = (doc.parent / unquote(url.path)).resolve()
                assert target.is_relative_to(ROOT) and target.exists(), f"{doc.name}: {destination}"
                local += 1
    print(f"PASS: {len(names)} image hashes and dimensions; {local} local links; {external} HTTPS references (not fetched)")


if __name__ == "__main__":
    check()
