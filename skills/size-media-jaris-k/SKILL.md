---
name: size-media-jaris-k
description: Pakai saat ada yang tanya ukuran media Jaris & K (LED, backlit static MRT, static Pasar Jaya, JPO, stand alone) atau butuh spek artwork final incl. bleed dan setting export. Jawab hanya dari database, bilang "tidak ada di database" kalau tidak ketemu.
---

# Size Media Jaris & K

Kategori library: **Bikin desain** (referensi spek artwork).

Bot referensi ukuran semua titik media Jaris & K. Desainer, AE, atau sales cukup sebut lokasi + panel, bot balikin size visual, bleed, ukuran artwork final, dan setting export. Angka dikutip dari tabel yang sudah dihitung, jadi bot tidak "ngarang" atau salah hitung.

## Kapan dipakai

- Desainer mau mulai bikin KV dan butuh canvas size yang benar (incl. bleed).
- AE / sales ditanya klien "ukuran titik X berapa?" dan mau jawab cepat tanpa buka file.
- QC sebelum kirim file ke vendor cetak atau ke tim LED: cek size & orientasi sudah sesuai.
- Brief multi-titik: butuh tabel size untuk 5–20 titik sekaligus.

**Jangan dipakai** untuk: harga, ketersediaan slot, durasi tayang, spek teknis LED (fps, bitrate, durasi loop). Semua itu tidak ada di database.

## Input yang perlu disiapkan

| Input | Wajib? | Contoh |
|---|---|---|
| Lokasi | Ya | Blok A, Fatmawati, Pasar Jaya Slipi, JPO Simprug |
| Panel / set / sisi | Ya (kalau ada) | AP3, SET5, arah Menteng |
| Kategori | Kalau titiknya ada di 2 kategori | LED / backlit |
| Kebutuhan | Opsional | "mau export buat cetak", "video LED" |

## Isi folder

| File | Fungsi |
|---|---|
| `system-prompt.md` | **Yang ditempel ke openbot.** All-in-one: aturan + format jawaban + anomali + database lengkap. |
| `DATABASE.md` | Tabel ukuran (auto-generated). Bisa di-upload sebagai knowledge file kalau bot-nya support. |
| `data/media.json` | Sumber kebenaran. Edit data di sini saja. |
| `build.py` | Hitung ulang artwork + px, tulis ulang `DATABASE.md` dan bagian database di `system-prompt.md`. |
| `prompts.md` | Prompt siap salin untuk user bot + prompt untuk update data. |

## Cara pasang di openbot

1. Buka `system-prompt.md`, salin dari baris **"KAMU ADALAH"** sampai akhir.
2. Tempel ke kolom *system prompt / instructions* di openbot. (±13 KB, ±4–5 rb token. Aman untuk hampir semua model.)
3. Kalau openbot punya knowledge base / file upload, boleh tambah `DATABASE.md`, tapi system prompt sudah cukup sendiri.
4. Tes pakai 5 pertanyaan di bagian **Uji cepat** di bawah. Kalau satu saja meleset, jangan rilis ke tim.

Platform lain (Custom GPT, Claude Project, n8n AI Agent node, bot WhatsApp) caranya sama: system prompt = isi `system-prompt.md`.

## Cara update data (titik baru / ukuran berubah)

1. Edit `data/media.json` (format baris: `[lokasi, set, panel, lebar, tinggi]` untuk LED/backlit).
2. Jalankan `python3 build.py`.
3. Tempel ulang `system-prompt.md` ke openbot. Commit perubahan ke repo supaya ada histori.

PIC data: tim media Jaris & K (owner angka). PIC bot: Harry (AI). Approver: Jan.

## Aturan inti (ringkas, detail di `system-prompt.md`)

| Kategori | Satuan | Bleed | Artwork final | Export rekomendasi |
|---|---|---|---|---|
| LED | px | Tidak ada | = size px | PNG/JPG sRGB atau MP4 H.264 di px persis |
| Backlit static | m | +5 cm atas & bawah | L x (T + 10 cm) | 1:1 @ 72 dpi, CMYK, TIFF/PDF |
| Static Pasar Jaya | m | +10 cm tiap sisi | (L + 20 cm) x (T + 20 cm) | 1:10 @ 300 dpi |
| JPO | m | tertulis +10 m ⚠️ → asumsi 10 cm | (L + 20 cm) x (T + 20 cm) | 1:10 @ 300 dpi |
| Stand alone | m (asumsi) | tertulis +10 m ⚠️ → asumsi 10 cm | (L + 20 cm) x (T + 20 cm) | 1:10 @ 300 dpi |

Fakta vs asumsi: angka size dan bleed adalah **fakta dari data Jan**. DPI, format file, dan safe area adalah **rekomendasi** (praktik umum large-format), final ikut spek vendor cetak / tim LED.

## ⚠️ Perlu dikonfirmasi Jan (bot sudah diset untuk menyebut ini, bukan diam-diam membetulkan)

| # | Temuan | Dampak kalau salah | Usulan |
|---|---|---|---|
| A1 | Urutan ukuran diasumsikan **Lebar x Tinggi** | Artwork terbalik orientasi | Konfirmasi 1 kalimat |
| A2 | Bleed JPO & Stand Alone tertulis **+10 m** | Bot pakai 10 cm. Kalau ternyata 5 cm, file kebesaran | Ganti jadi "cm" di sumber |
| A3 | Data setelah **JPO DAAN MOGOT** ada "..." | Titik JPO lain dijawab "tidak ada" | Kirim sisa datanya |
| A4 | Senayan Wisma Pati frontlit **16x8 tanpa satuan** | Diasumsikan meter | Konfirmasi satuan |
| A5 | Pasar Jaya **CIDENG TOMAS 6x12 m (H)**: angka portrait, label landscape | Artwork salah orientasi | Cek mana yang benar: 12x6 (H) atau 6x12 (V) |
| A6 | Titik muncul di LED **dan** backlit: HP6-HP7, CP1-CP2, FP5, LP35-LP39 (set beda-beda) | Bot bisa kasih size kategori yang salah | Konfirmasi: beda sisi / beda media? Bot sekarang tanya balik |
| A7 | LED LP2S-LP2N 3240x486 & LP4S-LP4N 4860x486 (rasio 6.7:1 & 10:1) | Kalau sebenarnya total beberapa layar, file harus dipecah | Konfirmasi per layar atau total |
| A8 | KLP. GADING "6 SCREEN: 288x384 px" | Per layar atau total? | Konfirmasi |
| A9 | Backlit "+5 cm top and bottom" dibaca 5 cm atas **dan** 5 cm bawah | Kalau maksudnya total 5 cm, tinggi lebih 5 cm | Konfirmasi |

Begitu dikonfirmasi: update `data/media.json` / teks anomali di `system-prompt.md`, jalankan `build.py`, tempel ulang.

## Contoh output

**Q:** "size backlit AP3 blok A berapa?"

```
📐 BLOK A · SET1 · AP1-AP4 · Backlit Static
Size visual   : 2 x 5 m (Portrait)
Bleed         : +5 cm atas & +5 cm bawah
Artwork final : 2 x 5.1 m
Export (rekomendasi): 5669 x 14457 px @ 72 dpi (1:1), CMYK, TIFF/PDF
Catatan       : -
```

**Q:** "JPO Rasuna Said arah Mampang"

```
📐 JPO RASUNA SAID · ARAH MAMPANG · Static JPO
Size visual   : 15 x 2.5 m (Landscape)
Bleed         : 10 cm tiap sisi
Artwork final : 15.2 x 2.7 m
Export (rekomendasi): 17953 x 3189 px (skala 1:10 @ 300 dpi), CMYK, TIFF/PDF
Catatan       : ⚠️ bleed di data tertulis +10 m, dihitung sebagai 10 cm, mohon konfirmasi.
```

**Q:** "LED Blok A AP5?" → "Tidak ada di database. LED di Blok A cuma AP29 (SET7, 486x972 px). Backlit AP5 juga tidak ada (range backlit Blok A: AP1-AP4, AP6-AP8, dst). Cek ke tim media Jaris & K ya."

## Uji cepat (wajib lolos sebelum rilis)

| Pertanyaan | Jawaban benar |
|---|---|
| "LED Fatmawati FP8 W" | SET4 FP7W-FP9W, 384x1152 px, Portrait, tanpa bleed |
| "backlit HP12" | Tidak ada di database (HP8-HP11 lalu HP13-HP16) |
| "HP6" (tanpa kategori) | Tampilkan LED SETSA3 324x810 px **dan** backlit SETSA2 2x5 m, lalu tanya yang mana |
| "Pasar Jaya Cideng Tomas" | 6x12 m, artwork 6.2x12.2 m, + flag A5 (label H vs angka portrait) |
| "size billboard Sudirman" | Tidak ada di database |
