---
name: laporan-teknis
description: Menyusun laporan teknis terstruktur (Executive Summary, Analisa Pembebanan, Desain Beton/Baja, Daftar Gambar CAD, dan Daftar Pustaka SNI) dari hasil kerja seluruh skill.
---

# SOP Laporan Teknis (Engineering Report)

1. Kumpulkan seluruh hasil dari skill yang berjalan:
   - `analisa-struktur`: beban $D, L, E$, kombinasi LRFD, dan gaya dalam ($M_u, V_u, P_u$).
   - `engineer-sipil` / `steel-structure`: dimensi elemen, mutu material, tulangan/baut/las, serta rasio kapasitas.
   - `drafter-cad`: daftar file `.dxf` dan preview `.png` yang dihasilkan.
2. Susun laporan dalam format Markdown (`.md`) yang rapi di folder `output/` dengan struktur wajib:
   - **1. Ringkasan Eksekutif & Data Proyek**
   - **2. Standar & Referensi Acuan** (daftar seluruh SNI/ISO yang disitasi)
   - **3. Analisa Struktur & Pembebanan** (lengkap dengan sitasi pasal/tabel)
   - **4. Desain Elemen Struktur** (beton/baja lengkap dengan sitasi)
   - **5. Daftar Gambar Detail (CAD)** (nama file `.dxf`, skala, dan catatan penting)
3. **Aturan Wajib:** Tidak boleh ada angka desain tanpa sitasi sumbernya. Jika ada bagian yang belum lengkap, tandai `[BELUM LENGKAP]` dan laporkan ke `project-manager`.
