from pathlib import Path
import re

for p in sorted(Path("site/knowledge").glob("*.html")):
    if p.name == "index.html":
        continue
    t = p.read_text(encoding="utf-8")
    main = re.search(r"<main id=\"main\">(.*?)</main>", t, re.S)
    text = re.sub(r"<script.*?</script>", "", main.group(1), flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", "", text)
    print(f"{len(text):4d} {p.name}")
