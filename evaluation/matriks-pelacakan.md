# Matriks Pelacakan Arsitektur (*Traceability Matrix*)

Matriks ini menghubungkan setiap **Driver** (`QA-01`–`QA-03`, `UC-01`–`UC-04`, `CON-01`–`CON-04`, `CRN-01`–`CRN-03`) ke **Iterasi ADD 3.0**, **ADR**, **Pola Desain**, **Target Diagram UML 2.5.1 (Tahap 3)**, serta **Evaluasi ATAM & Tes Aktual `T28` (Tahap 2)**.

---

## 1. Pelacakan 3 Skenario Kualitas (`QA-01` s.d. `QA-03`)

| ID QA | Target (ISO/IEC 25010) | Prioritas | Bukti Lapangan | Iterasi | ADR | Pola Desain & Kelas Utama | Target Diagram (Tahap 3) | Evaluasi ATAM & Tes (`T28`) | Status Bukti Aktual |
|---|---|---|---|---|---|---|---|---|---|
| **`QA-01`** | *Maintainability*: Ubah aturan pemetaan 15 kategori di `DispositionRuleEngine` `≤ 2 jam` tanpa ubah formulir publik | **(H, M)** | `wawancara-01`, `04`, `05`, `ss-01` | [`Iterasi 1`](../iterations/iterasi-01.md) | [`ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md) | **Strategy Pattern** (`DispositionRuleEngine`, `IDispositionStrategy`, `SensitiveRoutingStrategy`, `AcademicRoutingStrategy`, `GeneralRoutingStrategy`) | Package, Class, Component, Diagram Kelas Strategy, Gaya Arsitektur | `SP-01`, `TP-03`; **Tes 1 (`QA-01`)** | *Menunggu Tahap 2* |
| **`QA-02`** | *Security*: Mode Rahasia `100%` `[RAHASIA-TERLINDUNGI]` bagi Staf Unit, akses langsung *vault* ditolak `HTTP 403`, audit log `< 200 ms` | **(H, H)** | `wawancara-02`, `04`, `ss-02` | [`Iterasi 2`](../iterations/iterasi-02.md) | [`ADR-002`](../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md) | **Protection Proxy Pattern** (`IReportAccessService`, `AccessControlGuard`, `ReportDataService`, `IdentityVaultDB`, `AuditTrailLogger`) | Sequence Mode Rahasia, Component, Class, Diagram Kelas Protection Proxy | `SP-02`, `TP-01`, `RSK-01`, `RSK-03`; **Tes 2 (`QA-02`)** | *Menunggu Tahap 2* |
| **`QA-03`** | *Reliability*: `50` kiriman + bukti `≤ 10 MB` bersamaan tercatat `≥ 99,9%` meski gateway lambat, *retry* `≤ 3x`, `/amanah/cek` `< 2 detik` | **(H, H)** | `wawancara-01`, `03`, `05`, `ss-03`, `ss-04` | [`Iterasi 3`](../iterations/iterasi-03.md) & [`Iterasi 1`](../iterations/iterasi-01.md) | [`ADR-003`](../adr/ADR-003-antrean-notifikasi-asinkron.md), [`ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md) | **Repository Pattern** (`IEvidenceRepository`, `EvidenceObjectStore`, `ReportCoreDB`) + **Producer–Consumer** (`NotificationQueueBroker`, `NotificationWorker`) | Sequence Antrean, State Machine, Deployment, Blueprint, Diagram Kelas Repository & Antrean | `SP-03`, `TP-02`, `TP-03`, `RSK-02`; **Tes 3 (`QA-03`)** | *Menunggu Tahap 2* |

---

## 2. Pelacakan 4 Use Case Inti (`UC-01` s.d. `UC-04`)

| ID | Nama Use Case | Aktor | Iterasi | Komponen Utama | ADR | Target Diagram (Tahap 3) |
|---|---|---|---|---|---|---|
| **`UC-01`** | Kirim Laporan (Terbuka/Rahasia/Anonim) & Unggah Bukti `≤ 10 MB` | Pelapor (`SH-01`) | Iterasi 1, 2, 3 | `ReportController`, `ReportService`, `EvidenceObjectStore`, `IdentityVaultDB`, `ReportCoreDB` | `ADR-001`, `ADR-002`, `ADR-003` | Use Case, Activity, Sequence |
| **`UC-02`** | Tentukan Unit Tujuan Disposisi (5 Jenis & 15 Kategori) | Sistem / Admin (`SH-02`) | Iterasi 1 | `DispositionRuleEngine`, `IDispositionStrategy` | `ADR-001` | Use Case, Activity, Class, Strategy Pattern |
| **`UC-03`** | Buka & Tindak Lanjuti Laporan Mode Rahasia | Staf Unit (`SH-03`), Admin (`SH-02`) | Iterasi 2 | `AccessControlGuard`, `ReportDataService`, `IdentityVaultDB`, `AuditTrailLogger` | `ADR-002` | Use Case, Sequence Mode Rahasia, Proxy Pattern |
| **`UC-04`** | Lacak Status Tiket (`/amanah/cek`) & Terima Notifikasi | Pelapor (`SH-01`), Gateway Email/WA | Iterasi 3 | `ReportController`, `ReportCoreDB`, `NotificationQueueBroker`, `NotificationWorker`, `ExternalNotificationGateway` | `ADR-003` | Use Case, Sequence Antrean, State Machine |

---

## 3. Pelacakan Kendala (`CON-01`–`CON-04`) dan Concern (`CRN-01`–`CRN-03`)

| ID | Deskripsi Singkat | Iterasi | ADR | Cara Pemenuhan |
|---|---|---|---|---|
| **`CON-01`** | Portal publik & `/amanah/cek` tanpa login SSO | Iterasi 3 | `ADR-003` | Akses kirim dan cek tiket memakai kode `AMANAH-XXXXXX` tanpa login SSO. |
| **`CON-02`** | Berkas bukti maks `10 MB` (`PDF, JPG, PNG, DOCX, MP4, MP3`) | Iterasi 1 | `ADR-001` | Validasi tipe & ukuran di `EvidenceObjectStore` (`IEvidenceRepository`). |
| **`CON-03`** | 3 mode privasi (`Terbuka`, `Rahasia`, `Anonim`) | Iterasi 2 | `ADR-002` | Pemisahan `IdentityVaultDB` + penyamaran `[RAHASIA-TERLINDUNGI]` untuk Staf Unit. |
| **`CON-04`** | Kapasitas tim TI internal (PDTI UMI) terbatas | Iterasi 1, 3 | `ADR-001`, `ADR-003` | Modular Monolith ringan + pekerja antrean sederhana (menolak *Microservices* berat). |
| **`CRN-01`** | Perubahan aturan kategori tidak boleh merusak formulir publik | Iterasi 1 | `ADR-001` | Isolasi aturan rute memakai *Strategy Pattern* pada `DispositionRuleEngine`. |
| **`CRN-02`** | Data diri mode Rahasia tidak boleh bocor ke unit terlapor | Iterasi 2 | `ADR-002` | Gerbang satu pintu `AccessControlGuard` (*Protection Proxy*) + `IdentityVaultDB`. |
| **`CRN-03`** | Gangguan gateway Email/WA tidak boleh menggagalkan simpan tiket | Iterasi 3 | `ADR-003` | Pemisahan jalur notifikasi lewat `NotificationQueueBroker` (*retry* `≤ 3x` + DLQ). |
