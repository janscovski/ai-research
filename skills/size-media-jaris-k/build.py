#!/usr/bin/env python3
"""Generate DATABASE.md dari data/media.json (angka artwork + px dihitung di sini, bukan oleh bot).
Jalankan: python3 build.py   -> menulis DATABASE.md, lalu menyisipkannya ke system-prompt.md."""
import json, pathlib, re
from math import gcd

HERE = pathlib.Path(__file__).parent
D = json.loads((HERE / "data/media.json").read_text())

def fmt_m(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s

def px(m, dpi):
    return round(m / 0.0254 * dpi)

def orient(w, h):
    return "Landscape" if w > h else ("Portrait" if h > w else "Square")

def ratio(w, h):
    g = gcd(w, h); a, b = w // g, h // g
    return f"{a}:{b}" if a <= 40 and b <= 40 else f"{w/h:.2f}:1"

out = []
w = out.append
w("<!-- AUTO-GENERATED oleh build.py dari data/media.json. Jangan edit manual. -->")
w("# Database Size Media Jaris & K")
w("")
w("Versi data: 1 Des 2026 (dari Jan). Semua ukuran **Lebar x Tinggi**.")
w("Kolom *Artwork incl. bleed* dan *px* sudah dihitung, bot cukup mengutip, tidak perlu menghitung ulang.")
w("")

# LED
w("## 1. LED (digital, pixel exact, tanpa bleed)")
w("")
w("| Lokasi | Set | Panel | Size (px) | Orientasi | Rasio |")
w("|---|---|---|---|---|---|")
for loc, st, pn, W, H in D["led"]:
    w(f"| {loc} | {st or '-'} | {pn} | {W}x{H} | {orient(W,H)} | {ratio(W,H)} |")
w("")

# Backlit
w("## 2. Backlit Static (bleed +5 cm atas & bawah)")
w("")
w("Artwork = lebar tetap, tinggi + 10 cm (5 cm atas + 5 cm bawah). px = artwork 1:1 @ 72 dpi (rekomendasi).")
w("")
w("| Lokasi | Set | Panel | Visual (m) | Artwork incl. bleed (m) | px @72 dpi 1:1 | Orientasi |")
w("|---|---|---|---|---|---|---|")
for loc, st, pn, W, H in D["backlit"]:
    aw, ah = W, H + 0.10
    pw, ph = px(aw, 72), px(ah, 72)
    flag = (f" ⚠️ >30.000 px: pakai PSB, atau 1:10 @300 dpi = {px(aw,30)}x{px(ah,30)} px"
                if max(pw, ph) > 30000 else "")
    w(f"| {loc} | {st} | {pn} | {fmt_m(W)}x{fmt_m(H)} | {fmt_m(aw)}x{fmt_m(ah)} | {pw}x{ph}{flag} | {orient(W,H)} |")
w("")

def bigtable(rows, title, bleed_note, key_cols):
    w(title); w("")
    w(bleed_note); w("")
    w("| " + " | ".join(key_cols) + " | Visual (m) | Artwork incl. bleed (m) | File 1:10 @300 dpi (px) | Orientasi tertulis |")
    w("|" + "---|" * (len(key_cols) + 4))
    for r in rows:
        keys, (W, H, o) = r[:-3], r[-3:]
        aw, ah = W + 0.20, H + 0.20
        # 1:10 @300dpi == 1:1 @30dpi
        pw, ph = px(aw, 30), px(ah, 30)
        calc = {"Landscape": "H", "Portrait": "V"}.get(orient(W, H), "")
        warn = "" if calc == o else f" ⚠️ angka = {orient(W,H)}, tidak cocok"
        w("| " + " | ".join(keys) + f" | {fmt_m(W)}x{fmt_m(H)} | {fmt_m(aw)}x{fmt_m(ah)} | {pw}x{ph} | {o}{warn} |")
    w("")

bigtable(D["pasarjaya"], "## 3. Static Pasar Jaya (bleed +10 cm tiap sisi)",
         "Artwork = lebar + 20 cm, tinggi + 20 cm. File kerja rekomendasi: skala 1:10 @ 300 dpi (= 1:1 @ 30 dpi).",
         ["Lokasi"])
bigtable(D["jpo"], "## 4. Static JPO (bleed tertulis \"+10 m\" tiap sisi ⚠️)",
         "⚠️ Data asli menulis **+10 m**. Tabel ini memakai **asumsi 10 cm** (lebar + 20 cm, tinggi + 20 cm) sampai dikonfirmasi. Bot wajib menyebut asumsi ini.",
         ["JPO", "Sisi"])
bigtable(D["standalone"], "## 5. Stand Alone (bleed tertulis \"+10 m\" tiap sisi ⚠️)",
         "⚠️ Bleed memakai **asumsi 10 cm**. Ukuran asli ditulis \"16x8\" **tanpa satuan**, diasumsikan meter.",
         ["Lokasi", "Media"])

(HERE / "DATABASE.md").write_text("\n".join(out) + "\n")

sp = HERE / "system-prompt.md"
txt = sp.read_text()
txt = re.sub(r"<!-- DATABASE:START -->.*?<!-- DATABASE:END -->",
             lambda m: "<!-- DATABASE:START -->\n" + "\n".join(out[1:]) + "\n<!-- DATABASE:END -->", txt, flags=re.S)
sp.write_text(txt)
print("ok", len(D["led"]), len(D["backlit"]), len(D["pasarjaya"]), len(D["jpo"]), len(D["standalone"]))
