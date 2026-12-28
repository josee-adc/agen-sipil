---
name: akunting-proyek
description: Menghitung akuntansi proyek konstruksi (HPP vs Harga Jual, Margin vs Markup, Overhead, PPN, PPh Final Konstruksi Pasal 4 ayat 2, Termin/Retensi, dan Laporan Laba-Rugi Proyek) sesuai standar akuntansi & perpajakan Indonesia.
---

# SOP Akunting Proyek Konstruksi

## Cara Menggunakan Referensi (Hemat Token)
1. Baca `references/indeks-referensi.md` lalu buka `references/standar-akunting-konstruksi.md`.
2. Gunakan skrip Python untuk menghitung pembagian desimal, persentase pajak, dan rekonsiliasi laba-rugi agar presisi.

## Aturan Wajib
1. Selalu bedakan secara eksplisit antara **Markup dari HPP** ($\times (1 + r)$) dan **Margin dari Harga Jual** ($\div (1 - r)$) agar tidak terjadi selisih paham antara tim lapangan/QS dan tim Accounting.
2. Selalu pisahkan **Nilai DPP (sebelum PPN)**, **PPN**, **PPh Final Jasa Konstruksi** (`[PP No. 9 Tahun 2022]`), dan **Laba Bersih Realisasi** setelah pajak.
3. Jika status PKP atau kepemilikan SBU (1,75% vs 2,65% vs 4%) belum diketahui, nyatakan asumsi secara jelas.
