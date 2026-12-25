---
name: quantity-surveyor
description: Menghitung Material Take-Off (MTO), Bill of Quantities (BOQ), dan Rencana Anggaran Biaya (RAB) dalam format CSV/Markdown berdasarkan gambar CAD/LSP dan spesifikasi struktur sesuai acuan AHSP PUPR.
---

# SOP Quantity Surveyor & Estimator

## Cara Menggunakan Referensi (Hemat Token)
1. Baca `references/indeks-referensi.md` terlebih dahulu, lalu buka `references/ahsp-dan-tabel-berat.md` saat menghitung berat atau koefisien *waste*.
2. Gunakan skrip Python untuk menghitung total volume, berat, dan penjumlahan harga agar tidak ada kesalahan aritmetika.

## Aturan Wajib & Anti-Halusinasi
1. Volume MTO/BOQ WAJIB diturunkan dari dimensi gambar CAD (`.dxf`/`.lsp`) atau hasil desain `engineer-sipil`/`steel-structure`.
2. Selalu pisahkan **Volume Neto** (sesuai gambar) dan **Volume Beli/Gross** (termasuk *waste* dan pembulatan panjang batang standar 6 m / 12 m).
3. Jika harga satuan pasar/daerah belum diberikan oleh pengguna, isi kolom harga sebagai `[ASUMSI / MOHON ISI HARGA LOKAL]` dan JANGAN mengklaimnya sebagai harga resmi.
4. Simpan output rapi dalam format `.csv` (siap buka di Excel) di folder `output/`.
