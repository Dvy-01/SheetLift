"""Build the self-contained SheetLift page and viewer download."""
from base64 import b64encode
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
MODULES = ROOT / "node_modules"
DIST = ROOT / "dist"


def encode(data):
    return b64encode(data).decode("ascii")


def credits():
    notices = """SheetLift by DavyLabs. Third-party components included in this file.

Tesseract.js 7.0.0 and Tesseract.js-core 7.0.0
https://github.com/naptha/tesseract.js
English model from @tesseract.js-data/eng 1.0.0, 4.0.0_best_int
https://github.com/tesseract-ocr/tessdata_fast
ExcelJS 4.4.0
https://github.com/exceljs/exceljs
Inter
https://rsms.me/inter/
"""
    for name in (
        "tesseract.js/LICENSE.md",
        "tesseract.js/dist/tesseract.min.js.LICENSE.txt",
        "tesseract.js/dist/worker.min.js.LICENSE.txt",
        "tesseract.js-core/LICENSE",
        "exceljs/LICENSE",
    ):
        notices += f"\n{name}\n" + (MODULES / name).read_text(encoding="utf-8") + "\n"
    notices += (ASSETS / "Inter-License.txt").read_text(encoding="utf-8")
    return ('<details><summary>Credits and licenses</summary><pre style="white-space:pre-wrap">'
            + escape(notices) + '</pre></details>')


def build():
    worker = (MODULES / "tesseract.js-core/tesseract-core-simd-lstm.wasm.js").read_bytes()
    worker += b"\n;\n" + (MODULES / "tesseract.js/dist/worker.min.js").read_bytes()
    values = {
        "logo": encode((ASSETS / "DavyLabs-horizontal-dark.svg").read_bytes()),
        "font": encode((ASSETS / "inter.woff2").read_bytes()),
        "sample": encode((ASSETS / "Orders.png").read_bytes()),
        "lang": encode((MODULES / "@tesseract.js-data/eng/4.0.0_best_int/eng.traineddata.gz").read_bytes()),
        "worker": encode(worker),
        "ocr": (MODULES / "tesseract.js/dist/tesseract.min.js").read_bytes().decode(),
        "xlsx": (MODULES / "exceljs/dist/exceljs.min.js").read_bytes().decode(),
        "credits": credits(),
    }
    page = (ROOT / "template.html").read_text(encoding="utf-8")
    for key, value in values.items():
        page = page.replace(f"@@{key}@@", value)
    DIST.mkdir(exist_ok=True)
    app = DIST / "SheetLift.html"
    app.write_bytes(page.encode("utf-8"))
    with ZipFile(DIST / "SheetLift-Download.zip", "w", ZIP_DEFLATED) as archive:
        for path in (app, ASSETS / "Start-here.txt", ASSETS / "Orders.png"):
            archive.write(path, path.name)


if __name__ == "__main__":
    build()
