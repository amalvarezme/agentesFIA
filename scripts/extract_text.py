"""Extrae el texto del deck, una diapositiva por párrafo, para auditarlo con Morfeo (estilo_es.py auditar --txt)."""
import re, sys
from html import unescape
from pathlib import Path

h = (Path(__file__).resolve().parent.parent / "index.html").read_text()
for a in re.findall(r"<article.*?</article>", h, re.S):
    if "is-refs" in a or "is-cover" in a:
        continue
    for li in re.findall(r'<p class="lead">.*?</p>|<ul class="slide-list">.*?</ul>', a, re.S):
        print(re.sub(r"\s+([.,;])", r"\1", re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", li)))).strip() + "\n")
