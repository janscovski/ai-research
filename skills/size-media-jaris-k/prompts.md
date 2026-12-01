# Prompt siap salin: Size Media Jaris & K

Semua prompt di bawah dipakai **di dalam bot yang sudah dipasang `system-prompt.md`**. Kecuali prompt #4 (update data), yang dipakai di Claude/ChatGPT biasa.

---

## 1. Cek size satu titik

**Kapan:** mau mulai bikin artwork / jawab klien cepat.
**Input:** lokasi + panel (+ kategori kalau tahu).

```
Size [KATEGORI: LED / backlit / Pasar Jaya / JPO / stand alone] [LOKASI] [PANEL/SISI] berapa? Sekalian artwork final incl. bleed dan setting export-nya.
```

**Contoh output:**
```
📐 FATMAWATI · SET3 · FP5 · LED
Size visual   : 384 x 1600 px (Portrait)
Bleed         : tanpa bleed (LED pixel exact)
Artwork final : 384 x 1600 px
Export (rekomendasi): PNG/JPG sRGB atau MP4 H.264 di 384x1600 px. Durasi/fps cek ke tim media.
Catatan       : FP5 juga ada di backlit SET3 (2x6 m). Pastikan yang dimaksud LED.
```

---

## 2. Tabel size multi-titik (untuk brief / quotation)

**Kapan:** campaign pakai banyak titik, mau satu tabel untuk tim desain & vendor.
**Input:** daftar titik.

```
Bikinin tabel size untuk titik-titik ini, kolom: Lokasi | Panel | Kategori | Size | Artwork incl. bleed | Export. Tandai yang tidak ada di database dan yang punya catatan anomali.
- [titik 1]
- [titik 2]
- [titik ...]
```

**Contoh output:**

| Lokasi | Panel | Kategori | Size | Artwork incl. bleed | Export |
|---|---|---|---|---|---|
| BLOK A | AP1-AP4 (SET1) | Backlit | 2x5 m | 2x5.1 m | 5669x14457 px @72 dpi |
| PASAR JAYA | SLIPI | Static | 6x12 m (V) | 6.2x12.2 m | 7323x14409 px (1:10 @300 dpi) |
| CTVT SETIABUDI | TOTAL | LED | 3960x1440 px | 3960x1440 px | PNG/MP4 di px persis |
| BLOK A | AP5 | - | Tidak ada di database | - | - |

---

## 3. QC file sebelum kirim

**Kapan:** desainer sudah export, mau cek sebelum dikirim ke vendor / tim LED.
**Input:** titik + ukuran file yang dibuat.

```
QC dong: file untuk [LOKASI] [PANEL] [KATEGORI] ukurannya [L x T + satuan/px, dpi]. Sudah sesuai database + bleed belum? Kalau salah, apa yang harus diubah?
```

**Contoh output:**
"❌ Belum sesuai. Backlit AP10-AP13 (SET3) artwork final harus 2 x 4.1 m (5669x11622 px @72 dpi). File kamu 2 x 4 m, berarti bleed 5 cm atas & bawah belum ada. Extend canvas +5 cm atas dan bawah, jangan di-stretch."

---

## 4. Update database (pakai di Claude/ChatGPT biasa, bukan di bot)

**Kapan:** ada titik baru / ukuran berubah dari tim media.
**Input:** isi `data/media.json` sekarang + data baru.

```
Ini data/media.json database size media Jaris & K:
[tempel isi media.json]

Tambahkan/ubah data berikut, pertahankan format array yang sama, jangan ubah baris lain:
[tempel data baru dari tim media]

Kalau ada data yang ambigu (satuan hilang, orientasi tidak cocok dengan angka, range panel tumpang tindih), JANGAN dibetulkan. Tulis daftar temuan di bawah JSON.
```

**Contoh output:** JSON lengkap yang sudah di-update + daftar temuan seperti "LP46 ditulis 3x8 tanpa set, mau masuk SET11?". Setelah itu jalankan `python3 build.py` dan tempel ulang `system-prompt.md` ke openbot.
