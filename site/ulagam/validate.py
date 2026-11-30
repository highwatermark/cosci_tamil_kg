#!/usr/bin/env python3
"""Validate site/ulagam/ Book-World bundle, JS syntax, anchor integrity, and copyright hygiene."""
import json
import subprocess
from pathlib import Path

DIR = Path(__file__).resolve().parent
DATA = DIR / "data" / "kural_world.js"
PUBLIC_DOMAIN_COMMENTATORS = {"parimelazhagar", "manakkudavar"}

# 1. JS syntax check via node on world.js and kural_world.js
for js in [DIR / "world.js", DATA]:
    res = subprocess.run(["node", "--check", str(js)], capture_output=True, text=True)
    assert res.returncode == 0, f"JS syntax error in {js.name}: {res.stderr}"

# 2. Parse bundle JSON and verify every structural invariant
raw = DATA.read_text(encoding="utf-8").strip()
prefix = "window.BOOK_WORLD = "
assert raw.startswith(prefix) and raw.endswith(";"), "Unexpected kural_world.js wrapper"
W = json.loads(raw[len(prefix):-1])

chapters = W["chapters"]
verses = W["verses"]
ext = W["ext_verses"]

assert len(chapters) == 133, f"Expected 133 chapters, got {len(chapters)}"
assert len(verses) == 1330, f"Expected 1330 verses, got {len(verses)}"
assert len(W["beacons"]) == 13, f"Expected 13 beacons, got {len(W['beacons'])}"

# Verify verse -> chapter refs & copyright hygiene (no quotes for modern commentators)
modern_quotes = 0
for vid, v in verses.items():
    assert v["ch"] in chapters, f"Missing chapter {v['ch']} for {vid}"
    assert v["t"] and v["r"], f"Empty Tamil or reading on {vid}"
    for by, pos, q in v["pos"]:
        if by not in PUBLIC_DOMAIN_COMMENTATORS and q.strip():
            modern_quotes += 1
assert modern_quotes == 0, f"Found {modern_quotes} modern commentator quotes!"

# Verify all internal links & no undirected duplicates
seen_int = set()
for l in W["internal_links"]:
    assert l["a"] in verses and l["b"] in verses, f"Dangling internal link {l}"
    assert l["a"] != l["b"], f"Self link {l}"
    uk = (l["a"], l["b"]) if l["a"] < l["b"] else (l["b"], l["a"])
    assert uk not in seen_int, f"Duplicate undirected internal link {uk}"
    seen_int.add(uk)

# Verify all cross-century portals
for p in W["portals"]:
    assert p["v"] in verses, f"Dangling portal source {p}"
    assert p["to"] in ext, f"Missing external verse {p['to']}"

# Verify all 2526 beacons & shock anchors
for b in W["beacons"]:
    assert b["verse"] in verses, f"Missing beacon anchor {b['verse']}"
for s in W["shocks"]:
    for a in s["anchors"]:
        assert a in verses, f"Missing shock anchor {a}"

print(f"PASS: site/ulagam/ validated cleanly — {len(chapters)} chapters, {len(verses)} couplets, "
      f"{len(W['internal_links'])} unique internal sound links, {len(W['portals'])} cross-century portals, "
      f"{len(W['beacons'])} 2526 beacons, 0 modern quotes, JS syntax OK.")
