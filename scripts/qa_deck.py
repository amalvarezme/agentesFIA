"""Verifica el deck con Playwright: desbordes, recortes, texto pequeño, imágenes, navegación y errores.

uv run --no-project --with playwright python scripts/qa_deck.py [carpeta_capturas]
"""
import functools, http.server, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else None
SIZES = [("1920x1080", 1920, 1080, 0), ("1440x900", 1440, 900, 0), ("1366x768", 1366, 768, 0), ("1280x720", 1280, 720, 0), ("1024x768", 1024, 768, 0), ("1280x580", 1280, 580, 0), ("1100x540", 1100, 540, 0), ("860x860", 860, 860, 0),
        
         ("820x1180", 820, 1180, 1), ("390x844", 390, 844, 1), ("360x640", 360, 640, 1), ("844x390", 844, 390, 1)]
CHECK = """() => {
  const s = document.querySelector('.slide.is-active'), out = [], vw = innerWidth, stack = matchMedia('(max-aspect-ratio: 1/1) and (max-width: 1000px), (max-width: 560px)').matches, low = innerHeight < 560;
  const vis = e => e.offsetParent && getComputedStyle(e).visibility !== 'hidden';
  const name = e => e.tagName + '.' + (e.className.baseVal ?? e.className) + ' «' + (e.textContent || '').trim().slice(0, 40) + '»';
  if (document.documentElement.scrollWidth > vw + 1) out.push('scroll horizontal de página');
  if (s.scrollWidth > s.clientWidth + 1) out.push('scroll horizontal de diapositiva');
  for (const e of s.querySelectorAll('.slide-content,.slide-figure,.dg,.box,.stat,.data-table-wrapper,td,th,.cover-content')) {
    if (!vis(e)) continue;
    if (e.scrollWidth > e.clientWidth + 1 && e.clientWidth) out.push('desborde horizontal ' + name(e));
    if (!stack && !low && e.scrollHeight > e.clientHeight + 1 && e.clientHeight) out.push('desborde vertical ' + (e.scrollHeight - e.clientHeight) + 'px ' + name(e));
  }
  // Solapes entre bloques de texto (título, entradilla, lista, esquema, pie), en cualquier tamaño
  const parts = [...s.querySelectorAll('h2,.lead,.slide-list,.dg > *,.fig-caption,.lanes .box,.data-table,.shot')].filter(vis);
  for (let i = 0; i < parts.length; i++) for (let j = i + 1; j < parts.length; j++) { if (parts[i].contains(parts[j]) || parts[j].contains(parts[i])) continue;
    const a = parts[i].getBoundingClientRect(), b = parts[j].getBoundingClientRect();
    if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 2 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 2) out.push('solape ' + name(parts[i]) + ' / ' + name(parts[j])); }
  if (/">|<abbr|title=/.test(s.innerText)) out.push('resto de código en el texto');
  const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT); let min = 99, minT = '';
  const clip = s.getBoundingClientRect();
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.textContent.trim() || !vis(e) && !e.closest('svg')) continue;
    const r = document.createRange(); r.selectNodeContents(n); const b = r.getBoundingClientRect(); if (!b.width) continue;
    if (b.right > clip.right + 1 || b.left < clip.left - 1) out.push('texto fuera de la diapositiva ' + name(e));
    if (!stack && !low && b.bottom > clip.bottom + 1) out.push('texto por debajo del borde ' + name(e));
    let f = parseFloat(getComputedStyle(e).fontSize); const g = e.closest('svg'); if (g) f *= g.getScreenCTM().a;
    if (f < min) { min = f; minT = name(e); } }
  if (min < 10) out.push('texto de ' + min.toFixed(1) + 'px ' + minT);
  const boxes = [...s.querySelectorAll('.box,.stat')].filter(vis);
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) { const a = boxes[i].getBoundingClientRect(), b = boxes[j].getBoundingClientRect();
    if (boxes[i].contains(boxes[j]) || boxes[j].contains(boxes[i])) continue;
    if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1) out.push('cajas superpuestas ' + name(boxes[i]) + ' / ' + name(boxes[j])); }
  for (const i of s.querySelectorAll('img')) { if (!i.complete || !i.naturalWidth) out.push('imagen sin cargar ' + (i.src || i.dataset.src)); else { const b = i.getBoundingClientRect(), c = i.closest('.slide-figure,.slide').getBoundingClientRect();
    if (b.width < 20) out.push('imagen colapsada ' + i.src); if (b.right > c.right + 1 || (!stack && !low && b.bottom > c.bottom + 1)) out.push('imagen recortada ' + i.src); } }
  return { out, min };
}"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    for name, w, h, touch in SIZES:
        pg = b.new_context(viewport={"width": w, "height": h}, has_touch=bool(touch), reduced_motion="reduce").new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(f"http://127.0.0.1:{srv.server_port}/index.html")
        pg.evaluate("document.fonts.ready")
        n = pg.locator(".slide").count()
        small = 99
        for i in range(n):
            pg.wait_for_timeout(120)
            pg.evaluate("Promise.all([...document.querySelectorAll('.slide.is-active img')].map(i => i.decode().catch(() => 0)))")
            r = pg.evaluate(CHECK)
            small = min(small, r["min"])
            for m in r["out"]:
                bad += 1
                print(f"{name} #{i + 1}: {m}")
            if OUT:
                (OUT / name).mkdir(parents=True, exist_ok=True)
                pg.screenshot(path=str(OUT / name / f"{i + 1:02d}.png"))
            if i < n - 1:
                pg.keyboard.press("ArrowRight")
        end = pg.locator("#counter").inner_text()
        if end != f"{n} / {n}":
            bad += 1
            print(name, "navegación terminó en", end)
        for e in errs:
            bad += 1
            print(name, "error:", e)
        print(f"{name}: {n} diapositivas, texto mínimo {small:.1f}px")
    b.close()
print("SIN HALLAZGOS" if not bad else f"{bad} hallazgos")
sys.exit(bool(bad))
