# ADR-XXX: [Judul Keputusan Arsitektur yang Singkat dan Spesifik]

| Field | Keterangan |
|---|---|
| **ID** | `ADR-XXX` |
| **Judul** | [Judul keputusan] |
| **Status** | Usulan (*Proposed*) / Diterima (*Accepted*) / Digantikan (*Superseded*) |
| **Tanggal** | `DD Bulan YYYY` |
| **Pengambil Keputusan** | Kelompok 01 — Kelas C4 (Teknik Informatika UMI) |
| **Iterasi ADD 3.0** | Iterasi X (`iterations/iterasi-0X.md`) |
| **Driver Terkait** | `QA-XX`, `UC-XX`, `CON-XX`, `CRN-XX` |

---

## 1. Konteks

Jelaskan latar belakang masalah, fakta studi kasus (merujuk bukti wawancara/observasi di `evidence/`), driver kualitas (ISO/IEC 25010), serta kendala yang memaksa keputusan ini diambil. Bedakan secara jelas antara **Fakta**, **Asumsi**, dan **Target**.

## 2. Alternatif yang Dipertimbangkan

Bandingkan minimal dua alternatif konsep secara objektif terhadap driver prioritas.

| Alternatif | Deskripsi Singkat | Kelebihan | Kekurangan / Risiko | Status |
|---|---|---|---|---|
| **Alternatif A** | ... | ... | ... | Ditolak |
| **Alternatif B** | ... | ... | ... | **Dipilih** |

## 3. Keputusan

Nyatakan keputusan arsitektur secara tegas (menggunakan kalimat aktif: *"Kami memutuskan untuk..."*), sebutkan elemen/komponen, antarmuka, dan pola arsitektur/desain dengan penamaan yang konsisten lintas diagram.

## 4. Rasional

Jelaskan alasan teknis dan bisnis mengapa alternatif terpilih paling tepat memenuhi driver kualitas dan kendala proyek dibandingkan alternatif lainnya.

## 5. Konsekuensi

### A. Dampak Positif
- ...

### B. Dampak Negatif dan *Trade-off*
- ...

### C. Strategi Mitigasi
- ...

## 6. Kepatuhan dan Verifikasi

Sebutkan cara memverifikasi kepatuhan keputusan ini (tinjauan kode, diagram UML 2.5.1, serta skenario pengujian aktual `T28` pada `prototype/`). Jangan mengklaim hasil aktual sebelum pengujian selesai.

## 7. Rujukan

Cantumkan rujukan buku/standar kredibel dalam format **IEEE** serta berkas bukti internal yang relevan.
