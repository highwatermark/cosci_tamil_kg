"""Refresh the public evidence and assemble a portable, self-contained HTML reader."""
import base64
import json
import mimetypes
import re
import subprocess
import sys
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "dist"
UI = HERE / "ui"


def main():
    subprocess.run([sys.executable, "-I", str(HERE / "build.py")], check=True)
    data = (OUT / "data.js").read_text()
    atlas = json.loads(data.removeprefix("window.ATLAS = ").rstrip().removesuffix(";"))
    paths = {x["href"] for x in atlas["downloads"]}
    for report in atlas["reports"]:
        paths.update(re.findall(r'href="(evidence/[^"]+)"', report["html"]))
    assets = {}
    for path in sorted(paths):
        if path.startswith("evidence/reports/"):
            assert Path(path).stem in {x["id"] for x in atlas["reports"]}
            continue
        encoded = base64.b64encode((OUT / path).read_bytes()).decode("ascii")
        mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
        assets[path] = f"data:{mime};base64,{encoded}"
    count, concordance = runpy.run_path(str(HERE / "concordance.py"))["build"]()
    data += f'window.TAMIL_INDEX="{concordance}";window.TAMIL_UNIT_COUNT={count};'
    page = (UI / "page.html").read_text()
    for name, content in {"STYLES": (UI / "style.css").read_text(), "DATA": data,
                          "ASSETS": "window.offlineAssets="+json.dumps(assets)+";",
                          "APP": (UI / "app.js").read_text() + (UI / "visual.js").read_text() + (UI / "desk.js").read_text() + (UI / "explore.js").read_text()}.items():
        page = page.replace(f"/*{name}*/", re.sub(r"</script", r"<\\/script", content, flags=re.I))
    (OUT / "index.html").write_text(page)
    print(f"Created standalone HTML ({len(page.encode()):,} bytes, {len(assets)} embedded downloads)")


if __name__ == "__main__":
    main()
