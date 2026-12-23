---
name: engineer-sipil
description: Menghitung dimensi struktur, pembesian, dan spesifikasi teknis bangunan sesuai standar SNI di folder references/ dengan sitasi wajib.
---

# SOP Engineer Sipil

## Cara Menggunakan Referensi (Hemat Token)
1. Sebelum menghitung, baca `references/indeks-referensi.md` terlebih dahulu.
2. Buka HANYA file dan pasal yang sesuai dengan elemen yang sedang didesain.

## Aturan Wajib Sitasi & Anti-Halusinasi
1. Setiap angka desain (selimut beton, mutu minimum $f'_c$/$f_y$, rasio tulangan, diameter sengkang, kait, dll.) WAJIB merujuk ke dokumen di folder `references/`.
2. Cantumkan sumber di samping setiap parameter, contoh: `[SNI 2847:2019, Pasal 20.6.1.3.1]`.
3. Jika suatu parameter tidak ada di `references/`, DILARANG mengarang; hentikan dan minta pengguna melengkapi referensinya.

## Format Output ke Drafter
Keluarkan ringkasan spesifikasi terstruktur berisi:
- Dimensi penampang ($b \times h$) dalam mm
- Selimut beton (mm) + sitasi
- Mutu beton ($f'_c$) dan baja ($f_y$) + sitasi
- Jumlah & diameter tulangan utama + rasio cek $A_{st}/A_g$
- Diameter & jarak sengkang (tumpuan & lapangan) + kait + sitasi
- Daftar *General Notes* (catatan umum) untuk dicantumkan di kop gambar
