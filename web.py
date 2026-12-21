import csv
from difflib import get_close_matches
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
ALIASES = {"ذره": "ذرة"}

def search(crop, region):
    crop, region = crop.strip(), region.strip()
    crop = ALIASES.get(crop, crop)
    if not crop and not region:
        return "<p>اكتب اسم محصول أو منطقة.</p>"

    with (ROOT / "data" / "field_crops.csv").open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip the header.
        rows = [row for row in reader if len(row) >= 4]

    matches = [row for row in rows if crop in row[0] and region in row[2]]
    if matches:
        results = [
            f"<li><strong>{escape(row[0])}</strong><br>المنطقة: {escape(row[2])}"
            f"<br>الموسم: {escape(row[3])}</li>"
            for row in matches
        ]
        return "<ul>" + "".join(results) + "</ul>"

    message = "<p>ما في بيانات موثقة للبحث ده.</p>"
    names = sorted({row[0] for row in rows if row[0]})
    if crop and not any(crop in name for name in names):
        suggestions = get_close_matches(crop, names, n=3, cutoff=0.6)
        if suggestions:
            message += "<p>هل تقصد: " + escape("، ".join(suggestions)) + "؟</p>"
    return message

class PageHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path not in ("/", "/search"):
            self.send_error(404)
            return

        result = ""
        status = 200
        try:
            page = (ROOT / "index.html").read_text(encoding="utf-8")
            if url.path == "/search":
                fields = parse_qs(url.query)
                result = search(fields.get("crop", [""])[0], fields.get("region", [""])[0])
        except OSError:
            status = 500
            page = '<html lang="ar" dir="rtl"><p>تأكد من وجود index.html وملف data/field_crops.csv.</p></html>'

        body = page.replace("<!-- RESULTS -->", result).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8000), PageHandler) as server:
        print("Open http://127.0.0.1:8000 in your browser (Ctrl+C to stop).", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
