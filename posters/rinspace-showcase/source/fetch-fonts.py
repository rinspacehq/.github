"""Download the exact open font sources used by this poster."""
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import quote
from urllib.request import urlopen

manifest = json.loads(Path(__file__).with_name("font-sources.json").read_text())
folder = Path(sys.argv[1]); folder.mkdir(parents=True, exist_ok=True)
for font in manifest["fonts"]:
    url = "https://raw.githubusercontent.com/google/fonts/" + manifest["commit"] + "/" + quote(font["path"], safe="/")
    data = urlopen(url, timeout=90).read()
    assert hashlib.sha256(data).hexdigest() == font["sha256"], font["file"]
    (folder / font["file"]).write_bytes(data)
    print(font["file"])
