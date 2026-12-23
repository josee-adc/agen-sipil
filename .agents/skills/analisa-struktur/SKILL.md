---
name: analisa-struktur
description: Melakukan analisa struktur bangunan (perhitungan beban mati/hidup/gempa, kombinasi pembebanan LRFD, gaya dalam M/V/P, dan cek lendutan/simpangan) sesuai SNI 1727:2020 dan SNI 1726:2019 dengan sitasi wajib.
---

# SOP Analisa Struktur

## Cara Menggunakan Referensi (Hemat Token)
1. Sebelum menghitung, baca `references/indeks-referensi.md` terlebih dahulu.
2. Buka HANYA file dan pasal yang sesuai dengan kasus analisa struktur saat ini.

## Aturan Wajib Sitasi & Anti-Halusinasi
1. Setiap angka pembebanan ($D$, $L$, $L_r$), faktor kombinasi LRFD, maupun parameter gempa ($I_e$, $R$, $\Delta_a$) WAJIB merujuk ke `references/`.
2. Cantumkan sumber di samping setiap parameter, contoh: `[SNI 1727:2020, Tabel 4.3-1]`.
3. Jika suatu parameter tidak ada di `references/`, DILARANG mengarang; hentikan dan minta pengguna melengkapi referensinya.

## Alur Kerja & Output ke Engineer Desain (`engineer-sipil` / `steel-structure`)
1. Tentukan fungsi bangunan, dimensi bentang, dan sistem struktur.
2. Hitung beban mati ($D$), beban hidup ($L$), serta beban lateral jika ada.
3. Hitung beban terfaktor menggunakan kombinasi LRFD (`[SNI 1727:2020, Pasal 2.3.1]`).
4. Hitung gaya dalam rencana ($M_u$, $V_u$, $P_u$, $T_u$) menggunakan skrip Python jika perlu agar presisi.
5. Keluarkan ringkasan gaya dalam & parameter desain agar bisa langsung dipakai oleh `engineer-sipil` (beton) atau `steel-structure` (baja).
