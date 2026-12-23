---
name: steel-structure
description: Menghitung dimensi profil baja, sambungan baut/las, dan spesifikasi teknis struktur baja sesuai SNI 1729:2020 di folder references/ dengan sitasi wajib.
---

# SOP Steel Structure Engineer

## Cara Menggunakan Referensi (Hemat Token)
1. Sebelum menghitung, baca `references/indeks-referensi.md` terlebih dahulu.
2. Buka HANYA file dan pasal yang sesuai dengan elemen atau sambungan baja yang sedang didesain.

## Aturan Wajib Sitasi & Anti-Halusinasi
1. Setiap angka desain (mutu baja $F_y/F_u$, faktor $\phi$, kelangsingan $KL/r$, kuat baut/las, jarak tepi baut) WAJIB merujuk ke `references/`.
2. Cantumkan sumber di samping setiap parameter, contoh: `[SNI 1729:2020, Tabel J2.4]`.
3. Jika suatu parameter tidak ada di `references/`, DILARANG mengarang; hentikan dan minta pengguna melengkapi referensinya.

## Format Output ke Drafter
Keluarkan ringkasan spesifikasi terstruktur berisi:
- Nama & ukuran profil baja (mm)
- Mutu baja ($F_y$, $F_u$) + sitasi
- Detail sambungan: jenis & jumlah baut, diameter, jarak antar baut & jarak tepi, ketebalan pelat buhul/end-plate, serta ukuran kaki las + sitasi
- Daftar *General Notes* (catatan umum) untuk dicantumkan di kop gambar
