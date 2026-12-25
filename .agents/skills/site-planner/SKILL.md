---
name: site-planner
description: Menyusun Rencana Kerja & Syarat-syarat (RKS), metode pelaksanaan konstruksi, WBS, dan jadwal proyek / Kurva-S berdasarkan gambar kerja dan BOQ/RAB.
---

# SOP Site Planner & RKS

## Cara Menggunakan Referensi (Hemat Token)
1. Baca `references/indeks-referensi.md` lalu buka `references/standar-rks-dan-jadwal.md`.

## Aturan Wajib
1. Urutan pekerjaan di WBS/jadwal harus logis secara konstruksi (misalnya *rough-in* MEP sebelum plester; *erection* baja sebelum penutup atap).
2. Spesifikasi material di RKS harus **100% konsisten** dengan output `engineer-sipil`, `steel-structure`, `arsitek`, dan `quantity-surveyor`.
3. Jika menyusun Kurva-S dari BOQ/RAB, pastikan total bobot kumulatif tepat $100\%$ (gunakan Python untuk validasi penjumlahan).
