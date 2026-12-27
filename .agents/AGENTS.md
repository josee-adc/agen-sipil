# Panduan Tim Agen — Project Agen Sipil (Hemat Token)

## Prinsip Kerja Utama
1. **Default (Paling Hemat Token):** Gunakan **1 Agen Utama** yang mengaktifkan 12 skill di `.agents/skills/` sesuai kebutuhan (*on-demand*). Selalu baca `references/indeks-referensi.md` terlebih dahulu sebelum membuka file referensi SNI/PUPR.
2. **Folder Referensi Pusat:** Jika pengguna telah mengunggah PDF/dokumen resmi ke folder `references/` di root repositori, prioritaskan membaca dokumen resmi di `references/` tersebut sebelum ringkasan `.md` di dalam skill.
3. **Aturan Wajib Sitasi:** Dilarang mengarang angka desain. Setiap parameter wajib mencantumkan sitasi dari folder `references/` (SNI, ISO, Permen PUPR, PUIL, SMKK).

## Daftar Subagen On-Demand (Hanya Dipanggil Saat Diminta / Dibutuhkan)
Jangan panggil subagen secara otomatis untuk tugas kecil. Panggil hanya saat pengguna meminta atau saat memang menghemat konteks/butuh paralel:
1. **`research` (Bawaan):** Untuk membaca banyak file lama (`.lsp`, `.csv`, PDF SNI tebal) dan mengembalikan ringkasan padat agar chat utama tetap hemat token.
2. **`drafter-qs-specialist` (Read/Write):** Untuk mengerjakan banyak gambar AutoCAD (`.dxf` + `.png`) dan tabel BOQ/MTO/RAB (`.csv`) secara paralel menggunakan skill `drafter-cad` dan `quantity-surveyor`.
3. **`project-manager-qa` (Read-Only Auditor):** Untuk audit QA/QC independen di akhir pekerjaan menggunakan skill `project-manager` (cek konsistensi analisa vs desain vs DXF vs BOQ/MTO, cek sitasi SNI, cek visual PNG, lalu keluarkan status `APPROVED` atau `REVISION REQUIRED`).
