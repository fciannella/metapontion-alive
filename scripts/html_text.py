"""Print the visible text of an HTML file. Usage: python3 -I html_text.py <file> [max_chars] [stop_marker]"""
import html
import re
import sys

s = open(sys.argv[1], encoding="utf-8", errors="replace").read()
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
stop = sys.argv[3] if len(sys.argv) > 3 else None
s = re.sub(r"(?s)<(script|style).*?</\1>", "", s)
s = re.sub(r"<[^>]+>", "\n", s)
s = html.unescape(s)
text = "\n".join(l.strip() for l in s.split("\n") if l.strip())
if stop and stop in text:
    text = text[: text.index(stop)]
print(text[:limit])
