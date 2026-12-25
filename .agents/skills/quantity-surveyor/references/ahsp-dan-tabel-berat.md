# Ringkasan Acuan QS: Tabel Berat Material & AHSP PUPR

## 1. Berat Jenis Material Dasar
- Baja struktural & besi tulangan: **$7.850\text{ kg/m}^3$**
- Beton bertulang: **$2.400\text{ kg/m}^3$** (volume beton dihitung dalam $\text{m}^3$)
- Rumus cepat berat besi tulangan polos/ulir (kg/m): $W = 0{,}006165 \times d^2$ ($d$ dalam mm)
  - D10: $0{,}617\text{ kg/m}$ ($7{,}40\text{ kg/btg}$ 12 m)
  - D13: $1{,}042\text{ kg/m}$ ($12{,}50\text{ kg/btg}$ 12 m)
  - D16: $1{,}578\text{ kg/m}$ ($18{,}94\text{ kg/btg}$ 12 m)
  - D19: $2{,}226\text{ kg/m}$ ($26{,}71\text{ kg/btg}$ 12 m)
  - D22: $2{,}984\text{ kg/m}$ ($35{,}81\text{ kg/btg}$ 12 m)

## 2. Berat Profil Baja & Hollow Umum (kg/m)
- Pelat baja tebal $t$ (mm): $W = 7{,}85 \times t\text{ kg/m}^2$
- Hollow $40\times40\times2{,}0$: $\approx 2{,}33\text{ kg/m}$ (panjang standar $6\text{ m/btg}$)
- Hollow $50\times50\times2{,}0$: $\approx 2{,}96\text{ kg/m}$ (panjang standar $6\text{ m/btg}$)
- Hollow $50\times100\times2{,}0$: $\approx 4{,}53\text{ kg/m}$ (panjang standar $6\text{ m/btg}$)
- WF $150\times75\times5\times7$: $14{,}0\text{ kg/m}$ ($12\text{ m/btg}$)
- WF $200\times100\times5{,}5\times8$: $21{,}3\text{ kg/m}$ ($12\text{ m/btg}$)
- WF $250\times125\times6\times9$: $29{,}6\text{ kg/m}$ ($12\text{ m/btg}$)
- WF $300\times150\times6{,}5\times9$: $36{,}7\text{ kg/m}$ ($12\text{ m/btg}$)

## 3. Faktor Waste & Panjang Standar Komersial (Acuan AHSP PUPR)
- Besi tulangan & profil WF: panjang standar **$12\text{ m}$**, cadangan *waste* **$3\%\text{–}5\%$**
- Pipa/hollow besi & galvanis: panjang standar **$6\text{ m}$**, cadangan *waste* **$5\%\text{–}10\%$**
- Beton siap pakai (*ready mix*): cadangan *waste* **$3\%\text{–}5\%$**
- Baut, mur, ring, & kawat las: cadangan *waste* **$5\%\text{–}10\%$**

## 4. Format Wajib BOQ / MTO (`.csv`)
Kolom standar: `No`, `Uraian Pekerjaan / Item`, `Spesifikasi Material`, `Satuan`, `Volume Neto`, `Waste (%)`, `Volume Beli / Gross`, `Harga Satuan (Rp)`, `Total Harga (Rp)`, `Keterangan / Sumber`.
