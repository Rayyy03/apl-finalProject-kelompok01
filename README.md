# Final Project — Arsitektur Perangkat Lunak (ADD 3.0)

**Studi Kasus:** Layanan Pengaduan dan Pelaporan **AMANAH UMI** (`https://umi.ac.id/amanah`)  
**Subsistem Fokus (In-Scope):** *Subsistem Pengelolaan Laporan Mode Rahasia, Aturan Disposisi Kategori, dan Antrean Notifikasi Tiket*

Repository ini berisi seluruh artefak perancangan arsitektur menggunakan metode **Attribute-Driven Design (ADD) 3.0**, evaluasi **ATAM**, keputusan arsitektur (**ADR**), diagram standar **UML 2.5.1**, prototipe pengujian aktual (**`T28`**), dan laporan akhir PDF.

---

## 1. Identitas Proyek & Anggota Tim

| Keterangan | Isi |
|---|---|
| **Mata Kuliah** | Arsitektur Perangkat Lunak |
| **Program Studi** | Teknik Informatika — Universitas Muslim Indonesia (UMI) |
| **Kelas / Kelompok** | C4 / Kelompok 01 |
| **Dosen Pengampu** | Ir. Mardiyyah Hasnawi, S.Kom., M.T., MTA. |
| **Layanan Studi Kasus** | AMANAH UMI (`https://umi.ac.id/amanah`) |
| **Referensi UTS (Tugas 1)** | [Rayyy03/apl-tugas1-kelompok01](https://github.com/Rayyy03/apl-tugas1-kelompok01) |
| **Target Laporan Akhir** | [`report/FinalProject_C4_Kelompok01_AMANAH-UMI.pdf`](https://github.com/Rayyy03/apl-finalProject-kelompok01/blob/main/report/FinalProject_C4_Kelompok01_AMANAH-UMI.pdf) |

| Kode | Nama Lengkap | Stambuk / NIM | Akun GitHub |
|---|---|---|---|
| **A1** | Muhammad Widyadhana Rafi Putra | `13020240108` | [@Kiano-Ksl](https://github.com/Kiano-Ksl) |
| **A2** | Abrar Raynaldo Arifuddin | `13020240101` | [@Rayyy03](https://github.com/Rayyy03) |

Pembagian kerja 30 item (`T01`–`T30`, adil 15 `A1` dan 15 `A2`) tercatat di [`contributions/pembagian-tugas.md`](contributions/pembagian-tugas.md).

---

## 2. Ruang Lingkup (In-Scope & Out-of-Scope)

### Yang Dikerjakan (*In-Scope*)
Fokus hanya pada 3 modul yang saling terhubung:
1. **Modul 1 — `DispositionRuleEngine` (`QA-01` / *Maintainability*):** Memisahkan aturan pemetaan 5 jenis laporan dan 15 kategori ke unit tujuan memakai **Strategy Pattern**, agar perubahan aturan rute selesai `≤ 2 jam` tanpa mengubah tampilan formulir publik.
2. **Modul 2 — `AccessControlGuard` + `IdentityVaultDB` + `AuditTrailLogger` (`QA-02` / *Security*):** Melindungi data diri pelapor mode *Rahasia* memakai **Protection Proxy Pattern**, agar `100%` identitas tersamar (`[RAHASIA-TERLINDUNGI]`) saat dibuka Staf Unit, akses langsung ke *vault* ditolak `HTTP 403`, dan setiap akses tercatat di *audit log* `< 200 ms`.
3. **Modul 3 — `NotificationQueueBroker` + `NotificationWorker` + `EvidenceObjectStore` (`QA-03` / *Reliability*):** Memisahkan penyimpanan berkas bukti (`≤ 10 MB`) memakai **Repository Pattern** dan mengirim notifikasi tiket secara antrean asinkron (*retry* `≤ 3x`), agar `99,9%` dari 50 kiriman bersamaan tetap tercatat meski gateway notifikasi lambat dan cek tiket `/amanah/cek` `< 2 detik`.

### Di Luar Ruang Lingkup (*Out-of-Scope*)
1. Halaman berita, pengumuman, dan profil kampus (`umi.ac.id`).
2. Integrasi login SSO akademik (formulir publik tetap tanpa login SSO).
3. Dasbor analitik Pimpinan Universitas atau Satgas PPKS.
4. Manajemen akun pengguna internal dan server PDTI.

---

## 3. Struktur Repository

```text
.
├── README.md                 # Ringkasan proyek, ruang lingkup, dan checklist
├── adr/                      # 3 dokumen keputusan arsitektur (ADR-001 s.d. ADR-003)
├── contributions/            # Pembagian tugas T01–T30 (Lampiran C)
├── diagrams/                 # File .drawio dan .png/.svg (Tahap 3)
│   ├── architectural-style/  # Diagram Gaya Arsitektur & Diagram Pola Arsitektur (terpisah)
│   ├── blueprint/            # Blueprint Arsitektur
│   ├── context/              # Context Diagram
│   ├── design-patterns/      # 3 Diagram Kelas Pola Desain
│   ├── uml/                  # 8 Diagram UML 2.5.1
│   └── utility-tree/         # Utility Tree (H/M/L)
├── evaluation/               # Evaluasi ATAM dan Matriks Pelacakan
├── evidence/                 # Bukti wawancara, observasi, dan hasil pengujian T28 (Lampiran B)
├── iterations/               # Dokumentasi 3 iterasi ADD 3.0
├── prototype/                # Rencana & kode prototipe pengujian QA (Tahap 2)
└── report/                   # Target laporan akhir PDF (Tahap 4)
```

---

## 4. Ringkasan Driver, 3 Iterasi ADD 3.0, dan 3 Pola Desain

### Driver Utama
- **Use Case:** `UC-01` (Kirim Laporan & Bukti ≤ 10 MB), `UC-02` (Disposisi Kategori ke Unit Tujuan), `UC-03` (Buka & Tindak Lanjut Laporan Mode Rahasia), `UC-04` (Cek Tiket `/amanah/cek` & Notifikasi Status).
- **Skenario QA (ISO/IEC 25010):** `QA-01` (*Maintainability*), `QA-02` (*Security*), `QA-03` (*Reliability*).
- **Kendala (`CON-01`–`CON-04`) & Concern (`CRN-01`–`CRN-03`):** Tanpa SSO publik, bukti maks 10 MB (`PDF, JPG, PNG, DOCX, MP4, MP3`), 3 mode privasi, tim PDTI terbatas, isolasi aturan rute, anti-kebocoran data diri, dan isolasi gangguan gateway.

### Alur 3 Iterasi & 3 Pola Desain

| Iterasi | Fokus Driver | Pola Arsitektur | Pola Desain (GoF / Enterprise) | Kelas Utama | ADR |
|---|---|---|---|---|---|
| [`Iterasi 1`](iterations/iterasi-01.md) | `QA-01`, `UC-01`, `UC-02`, `CON-02`, `CON-04`, `CRN-01` | Modular Monolith Berlapis + Penyimpanan Berkas Terpisah | **1. Strategy Pattern** & **3. Repository Pattern** | `DispositionRuleEngine`, `IDispositionStrategy` (`SensitiveRoutingStrategy`, `AcademicRoutingStrategy`, `GeneralRoutingStrategy`), `IReportRepository` (`ReportCoreDB`), `IEvidenceRepository` (`EvidenceObjectStore`) | [`ADR-001`](adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md) |
| [`Iterasi 2`](iterations/iterasi-02.md) | `QA-02`, `UC-03`, `CON-03`, `CRN-02` | Gerbang Keamanan & Pemisahan Basis Data Identitas | **2. Protection Proxy Pattern** | `IReportAccessService`, `AccessControlGuard`, `ReportDataService`, `IdentityVaultDB`, `AuditTrailLogger` | [`ADR-002`](adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md) |
| [`Iterasi 3`](iterations/iterasi-03.md) | `QA-03`, `UC-04`, `CON-01`, `CRN-03` | Antrean Pesan Asinkron (*Asynchronous Message Queue*) | *(Menggunakan Repository Pattern pada `ReportCoreDB` berindeks unik)* | `NotificationQueueBroker`, `NotificationWorker`, `ExternalNotificationGateway`, `ReportCoreDB` | [`ADR-003`](adr/ADR-003-antrean-notifikasi-asinkron.md) |

---

## 5. Prototipe & Hasil Pengujian Aktual (`T28`)

Prototipe ringan berbasis **Python 3 + FastAPI + SQLite lokal** (4 endpoint inti & skrip uji otomatis `run_tests.py` untuk `QA-01`, `QA-02`, `QA-03`) tersedia di [`prototype/`](prototype/README.md), dengan bukti hasil pengujian aktual tersimpan di [`evidence/hasil-pengujian/laporan-uji-t28.md`](evidence/hasil-pengujian/laporan-uji-t28.md) dan [`hasil-uji-t28.json`](evidence/hasil-pengujian/hasil-uji-t28.json).

---

## 6. Ketentuan Laporan Akhir & Checklist Progres

- **Berkas:** `report/FinalProject_C4_Kelompok01_AMANAH-UMI.pdf`
- **Format:** 25–30 halaman BAB I–VI (maks 30 halaman), A4, Calibri 11 pt, margin 2 cm, spasi 1,15, sitasi IEEE minimal 5 sumber, dilengkapi Lampiran A (ADR), B (Bukti), dan C (`T01`–`T30`).

### Checklist
- [x] **Tahap 1:** Struktur repo bersih, `README.md`, bukti wawancara & observasi, 3 ADR, 3 iterasi ADD 3.0, evaluasi ATAM, matriks pelacakan, dan pembagian `T01`–`T30` (15/15).
- [x] **Tahap 2:** Bangun prototipe ringan FastAPI + SQLite (`prototype/`) dan jalankan pengujian aktual 3 skenario QA (`T28`) pada Windows 11 + simpan log & tangkapan layar di `evidence/hasil-pengujian/`.
- [x] **Tahap 3:** Buat seluruh 19 diagram `.drawio` + `.png` (8 diagram konseptual berlegenda, 8 diagram standar OMG UML 2.5.1, dan 3 diagram kelas Pola Desain) di `diagrams/`.
- [x] **Tahap 4:** Lengkapi evaluasi ATAM (Non-Risiko & bukti `T28`), rincian komponen & cloud (`evaluation/komponen-dan-cloud.md`), matriks pelacakan, pembagian `T01`–`T30`, serta laporan resmi `report/FinalProject_C4_Kelompok01_AMANAH-UMI.docx`.
