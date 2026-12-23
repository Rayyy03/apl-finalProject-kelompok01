# Lampiran C — Pembagian Tugas dan Log Kontribusi Anggota (`T01`–`T30`)

**Mata Kuliah:** Arsitektur Perangkat Lunak (Final Project — ADD 3.0)  
**Kelas / Kelompok:** C4 / Kelompok 01  
**Layanan Studi Kasus:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)

---

## 1. Daftar Anggota Resmi & Kode PIC

| Kode PIC | Nama Lengkap | Stambuk / NIM | Akun GitHub | Peran Utama |
|---|---|---|---|---|
| **A1** | Muhammad Widyadhana Rafi Putra | `13020240108` | [@Kiano-Ksl](https://github.com/Kiano-Ksl) | Arsitek Modul Disposisi, ADR, Diagram Struktural/Perilaku & Penyusunan Laporan Akhir |
| **A2** | Abrar Raynaldo Arifuddin | `13020240101` | [@Rayyy03](https://github.com/Rayyy03) | Arsitek Keamanan & Antrean Notifikasi, Evaluasi ATAM, Prototipe & Uji Aktual (`T28`) |

---

## 2. Matriks Pembagian Tugas dan Status Pekerjaan (`T01`–`T30`)

Seluruh 30 item dibagi merata: **15 item untuk `A1`** dan **15 item untuk `A2`**. Status yang dipakai hanya **`Selesai`**, **`Tunda`**, atau **`Gagal`**.

| ID | Item Pekerjaan | PIC | Status | Bukti | Alasan / Tindak Lanjut |
|---|---|---|---|---|---|
| `T01` | Restrukturisasi repository Final Project, pembersihan berkas duplikat/kosong, dan penyusunan `README.md` | `A1` | **Selesai** | [`README.md`](../README.md) | Struktur folder rapi dan sudah diringkas siap unggah ke GitHub. |
| `T02` | Kurasi & anonimisasi bukti wawancara (`R1`–`R5`) dan 4 tangkapan layar observasi portal AMANAH UMI | `A2` | **Selesai** | [`evidence/wawancara/`](../evidence/wawancara/), [`evidence/observasi/`](../evidence/observasi/) | Semua responden anonim dan tangkapan layar bebas data pribadi. |
| `T03` | Perumusan masalah nyata, tujuan desain, dan batas ruang lingkup (*In-Scope* & *Out-of-Scope*) | `A1` | **Selesai** | [`README.md`](../README.md), [`evidence/observasi/catatan-observasi.md`](../evidence/observasi/catatan-observasi.md) | Ruang lingkup terkunci pada 1 subsistem inti (3 modul); siap masuk BAB I PDF. |
| `T04` | Pemetaan stakeholder *In-Scope* dan pembuatan **Context Diagram** berlegenda (`.drawio` + `.png`) | `A1` | **Tunda** | `diagrams/context/.gitkeep` | Dijadwalkan pada Tahap 3 agar sinkron 100% dengan prototipe. |
| `T05` | Spesifikasi 4 Use Case inti (`UC-01`–`UC-04`), kendala (`CON-01`–`CON-04`), dan *concerns* (`CRN-01`–`CRN-03`) | `A2` | **Selesai** | [`iterations/`](../iterations/), [`evaluation/matriks-pelacakan.md`](../evaluation/matriks-pelacakan.md) | Daftar ID konsisten sudah terkunci di semua dokumen Tahap 1. |
| `T06` | Perumusan 3 skenario QA ISO/IEC 25010 (`QA-01`–`QA-03`) dan pembuatan **Utility Tree** (H/M/L, `.drawio` + `.png`) | `A2` | **Tunda** | Teks 3 QA di [`iterations/`](../iterations/); diagram di `diagrams/utility-tree/.gitkeep` | Teks 6-bagian 3 QA sudah selesai; gambar `.drawio` dikerjakan pada Tahap 3. |
| `T07` | Pelaksanaan ADD 3.0 **Iterasi 1** — Modular Monolith, `DispositionRuleEngine`, dan `EvidenceObjectStore` (`QA-01`) | `A1` | **Selesai** | [`iterations/iterasi-01.md`](../iterations/iterasi-01.md) | Langkah 2–7 ADD 3.0 lengkap dengan ≥ 2 alternatif per driver. |
| `T08` | Pelaksanaan ADD 3.0 **Iterasi 2** — `AccessControlGuard`, `IdentityVaultDB`, dan `AuditTrailLogger` (`QA-02`) | `A2` | **Selesai** | [`iterations/iterasi-02.md`](../iterations/iterasi-02.md) | Langkah 2–7 ADD 3.0 lengkap dengan ≥ 2 alternatif per driver. |
| `T09` | Pelaksanaan ADD 3.0 **Iterasi 3** — `NotificationQueueBroker`, `NotificationWorker` (*retry* ≤ 3x), dan `/amanah/cek` (`QA-03`) | `A2` | **Selesai** | [`iterations/iterasi-03.md`](../iterations/iterasi-03.md) | Langkah 2–7 ADD 3.0 lengkap sampai status akhir semua driver. |
| `T10` | Pembuatan **Blueprint Arsitektur** berlegenda (`.drawio` + `.png`) | `A1` | **Tunda** | `diagrams/blueprint/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T11` | Pembuatan **Diagram Gaya Arsitektur** terpisah — Modular Monolith berlegenda (`.drawio` + `.png`) | `A1` | **Tunda** | `diagrams/architectural-style/.gitkeep` | Dijadwalkan pada Tahap 3 (dipisah dari Diagram Pola Arsitektur). |
| `T12` | Pembuatan **Diagram Pola Arsitektur** terpisah — Security Vault, Object Storage & Antrean Pesan berlegenda (`.drawio` + `.png`) | `A2` | **Tunda** | `diagrams/architectural-style/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T13` | Pembuatan **UML 2.5.1 Use Case Diagram** (semua aktor manusia & sistem luar pakai *stick figure*, garis lurus tanpa panah) | `A1` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3 dengan cek kepatuhan UML 2.5.1. |
| `T14` | Pembuatan **UML 2.5.1 Class Diagram** subsistem inti (`.drawio` + `.png`) | `A2` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3 agar cocok 100% dengan kode prototipe. |
| `T15` | Pembuatan **UML 2.5.1 Component Diagram** (`.drawio` + `.png`) | `A1` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T16` | Pembuatan **UML 2.5.1 Deployment Diagram** & spesifikasi infrastruktur ringan PDTI (`.drawio` + `.png`) | `A2` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T17` | Pembuatan **UML 2.5.1 Sequence Diagram** (alur Rahasia + `HTTP 403` dan antrean notifikasi *retry* ≤ 3x) | `A2` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T18` | Pembuatan **UML 2.5.1 Activity Diagram** pengiriman laporan & disposisi | `A1` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T19` | Pembuatan **UML 2.5.1 State Machine Diagram** siklus hidup tiket `AMANAH-XXXXXX` | `A1` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T20` | Pembuatan **UML 2.5.1 Package Diagram** struktur modul Modular Monolith | `A1` | **Tunda** | `diagrams/uml/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T21` | Pembuatan **Diagram Kelas Pola Desain 1 — Strategy Pattern** (`DispositionRuleEngine`) | `A1` | **Tunda** | `diagrams/design-patterns/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T22` | Pembuatan **Diagram Kelas Pola Desain 2 — Protection Proxy Pattern** (`AccessControlGuard`) | `A2` | **Tunda** | `diagrams/design-patterns/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T23` | Pembuatan **Diagram Kelas Pola Desain 3 — Repository & Antrean Notifikasi** (`EvidenceObjectStore` & `NotificationQueueBroker`) | `A2` | **Tunda** | `diagrams/design-patterns/.gitkeep` | Dijadwalkan pada Tahap 3. |
| `T24` | Penyusunan lengkap **ADR** (`ADR-001`, `ADR-002`, `ADR-003`) dan templat `ADR-000` di `adr/` | `A1` | **Selesai** | [`adr/ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md), [`adr/ADR-002`](../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md), [`adr/ADR-003`](../adr/ADR-003-antrean-notifikasi-asinkron.md) | Memuat seluruh kolom wajib tugas & rujukan IEEE. |
| `T25` | Evaluasi arsitektur **ATAM** (*sensitivity point*, *trade-off point*, risiko, dan bukti uji aktual) | `A2` | **Tunda** | Draf desain: [`evaluation/atam.md`](../evaluation/atam.md) | Draf ATAM sudah dibuat; status `Tunda` menunggu integrasi hasil tes nyata `T28`. |
| `T26` | Penyusunan & finalisasi **Matriks Pelacakan** (Driver → Iterasi → ADR → Diagram → ATAM & `T28`) | `A1` | **Tunda** | Draf awal: [`evaluation/matriks-pelacakan.md`](../evaluation/matriks-pelacakan.md) | Menunggu tautan diagram Tahap 3 dan hasil uji aktual `T28`. |
| `T27` | Pembangunan **prototipe ringan** 4 endpoint & 3 modul pola desain (`prototype/src/`) | `A2` | **Tunda** | Rencana: [`prototype/README.md`](../prototype/README.md) | Dijadwalkan pada **Tahap 2** setelah Tahap 1 aman di GitHub. |
| `T28` | **Pengujian aktual skenario QA** (`QA-01`, `QA-02`, `QA-03`) pada prototipe & simpan log bukti nyata | `A2` | **Tunda** | Rencana: [`prototype/README.md`](../prototype/README.md); target: `evidence/hasil-pengujian/` | Dijadwalkan pada **Tahap 2** setelah `T27`; tidak ada angka uji yang dikarang. |
| `T29` | Penyusunan **Laporan Akhir PDF** 25–30 halaman BAB I–VI (A4, Calibri 11 pt, margin 2 cm, spasi 1,15, IEEE ≥ 5 sumber) | `A1` | **Tunda** | Target: `report/FinalProject_C4_Kelompok01_AMANAH-UMI.pdf` | Dijadwalkan pada **Tahap 4** setelah Tahap 2 dan Tahap 3 selesai. |
| `T30` | Audit konsistensi akhir (penamaan lintas diagram, checklist README, tautan commit, & unggah link LMS Kalam) | `A2` | **Tunda** | [`README.md`](../README.md), [`contributions/pembagian-tugas.md`](pembagian-tugas.md) | Dilakukan bertahap (setor link awal malam ini, audit final setelah `T29`). |

---

## 3. Rekap Status & Distribusi Beban Kerja (`T01`–`T30`)

### A. Rekap Status Keseluruhan

| Status | Jumlah Item | Persentase | Daftar ID Item |
|---|---:|---:|---|
| **Selesai** | **8** | 26,7% | `T01`, `T02`, `T03`, `T05`, `T07`, `T08`, `T09`, `T24` |
| **Tunda** | **22** | 73,3% | `T04`, `T06`, `T10`–`T23`, `T25`–`T30` |
| **Gagal** | **0** | 0,0% | — |
| **Total** | **30** | **100,0%** | `T01`–`T30` |

### B. Rekap Beban Kerja per PIC (15 / 15)

| Kode PIC | Nama Anggota | Selesai | Tunda | Gagal | Total Item | Persentase |
|---|---|---:|---:|---:|---:|---:|
| **`A1`** | Muhammad Widyadhana Rafi Putra (`13020240108`) | 4 | 11 | 0 | **15** | 50,0% |
| **`A2`** | Abrar Raynaldo Arifuddin (`13020240101`) | 4 | 11 | 0 | **15** | 50,0% |
| **Total** | **Kelompok 01 — Kelas C4** | **8** | **22** | **0** | **30** | **100,0%** |
