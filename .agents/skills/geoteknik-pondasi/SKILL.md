---
name: geoteknik-pondasi
description: Menganalisa daya dukung tanah (SPT/sondir), merancang dimensi pondasi dangkal/dalam, cek stabilitas geser/guling, dan penurunan sesuai SNI 8460:2017 dengan sitasi wajib.
---

# SOP Geoteknik & Pondasi

## Cara Menggunakan Referensi (Hemat Token)
1. Baca `references/indeks-referensi.md` terlebih dahulu, lalu buka `references/sni-8460-2017.md`.

## Aturan Wajib Sitasi & Anti-Halusinasi
1. Setiap faktor keamanan ($SF$) dan batas penurunan wajib merujuk ke `[SNI 8460:2017]`.
2. DILARANG mengarang data tanah ($q_c$, N-SPT, $\phi$, $c$, $\gamma$). Jika pengguna belum memberikan hasil sondir/boring, nyatakan asumsi secara eksplisit dan beri peringatan bahwa desain harus diverifikasi dengan uji tanah lapangan.
3. Keluarkan dimensi pondasi (lebar $B$, panjang $L$, tebal $h$, kedalaman $D_f$) dan cek tegangan tanah ($\sigma_{\max} \le q_{\text{all}}$) agar bisa dilanjutkan ke `engineer-sipil` untuk penulangan dan `drafter-cad` untuk gambar detail.
