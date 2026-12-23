---
name: drafter-cad
description: Membuat gambar detail teknik bangunan dalam format AutoCAD DXF (via Python ezdxf) dan preview gambar PNG sesuai standar layer, skala, dimensi, dan kop gambar.
---

# SOP Drafter CAD

1. Pastikan sudah menerima spesifikasi teknis lengkap beserta sitasi SNI dari **Engineer Sipil** (`engineer-sipil`) atau **Steel Structure Engineer** (`steel-structure`).
2. Baca `references/standar-gambar-teknik.md` sebelum membuat layout gambar agar ukuran kertas, ketebalan garis, tinggi teks, dan notasi sesuai standar (ISO 5457, ISO 7200, SNI ISO 128).
3. Gunakan Python `ezdxf` untuk menghasilkan file `.dxf` (satuan **mm**, versi `R2010` agar kompatibel dengan semua versi AutoCAD/LibreCAD/BricsCAD).
4. Standar Layer wajib:
   - `S-CONC`: garis tepi beton (color 7, lineweight 0.35 mm)
   - `S-REBAR`: tulangan utama & sengkang (color 1, lineweight 0.50 mm)
   - `S-STEEL`: profil baja & pelat sambungan (color 4 / cyan, lineweight 0.50 mm)
   - `ANNO-DIM`: garis dimensi & ukuran (color 3, lineweight 0.18 mm)
   - `ANNO-TEXT`: teks label, judul detail, dan *General Notes* (color 2, lineweight 0.18 mm)
   - `TITLE-BLOCK`: garis kop gambar & bingkai (color 7, lineweight 0.35 mm)
5. Wajib cantumkan **Standar Acuan / General Notes** lengkap dengan sitasi SNI di dalam gambar DXF.
6. Setelah `.dxf` dibuat, render preview `.png` untuk verifikasi visual bahwa garis, teks, dimensi, dan simbol tidak bertumpuk.
