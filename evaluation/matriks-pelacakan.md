# Matriks Pelacakan Arsitektur (*Traceability Matrix*)

Matriks ini menghubungkan seluruh **Driver** (`QA-01`–`QA-03`, `UC-01`–`UC-04`, `CON-01`–`CON-04`, `CRN-01`–`CRN-03`) ke **Iterasi ADD 3.0**, **ADR**, **Pola Desain**, **19 Diagram Final (`.drawio` + `.png`)**, serta **Evaluasi ATAM & Bukti Pengujian Aktual `T28` (Windows 11)**.

---

## 1. Pelacakan 3 Skenario Kualitas (`QA-01` s.d. `QA-03`)

| ID QA | Target (ISO/IEC 25010) | Prioritas | Iterasi | ADR | Pola & Kelas Utama | Diagram Terkait (`.drawio` / `.png`) | Evaluasi ATAM & Bukti Aktual (`T28`) | Status |
|---|---|---|---|---|---|---|---|---|
| **`QA-01`** | *Maintainability*: Ubah aturan pemetaan 15 kategori di `DispositionRuleEngine` `≤ 2 jam` tanpa ubah UI/Controller publik | **(H, M)** | [`Iterasi 1`](../iterations/iterasi-01.md) | [`ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md) | **Strategy Pattern** (`DispositionRuleEngine`, `IDispositionStrategy`, `Sensitive/Academic/GeneralRoutingStrategy`) | `utility-tree`, `sketsa-iterasi-01`, `gaya-modular-monolith`, `02-class`, `03-component`, `04-package`, `01-strategy-pattern` | `SP-01`, `TP-03`, `NR-01`; **LULUS** (+7 baris strategi, `0` baris berubah di `main.py`, `0s` *downtime*) | **Terverifikasi** |
| **`QA-02`** | *Security*: Mode Rahasia `100%` `[RAHASIA-TERLINDUNGI]` bagi `UnitStaff`, akses langsung vault ditolak `HTTP 403`, audit log `< 200 ms` | **(H, H)** | [`Iterasi 2`](../iterations/iterasi-02.md) | [`ADR-002`](../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md) | **Protection Proxy Pattern** (`IReportAccessService`, `AccessControlGuard`, `ReportDataService`, `IdentityVaultDB`, `AuditTrailLogger`) | `utility-tree`, `sketsa-iterasi-02`, `pola-vault-dan-queue`, `02-class`, `03-component`, `05-sequence`, `02-protection-proxy` | `SP-02`, `TP-01`, `RSK-01`, `RSK-03`, `NR-02`; **LULUS** (`100%` masking `10/10`, `100%` HTTP 403 `10/10`, audit `p95=19,40 ms`) | **Terverifikasi** |
| **`QA-03`** | *Reliability*: `50` kiriman + bukti `≤ 10 MB` bersamaan tercatat `≥ 99,9%` saat gateway lambat, *retry* `≤ 3x` → DLQ, `/amanah/cek` `< 2 detik` | **(H, H)** | [`Iterasi 3`](../iterations/iterasi-03.md) & [`Iterasi 1`](../iterations/iterasi-01.md) | [`ADR-003`](../adr/ADR-003-antrean-notifikasi-asinkron.md), [`ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md) | **Repository Pattern** (`IReportRepository`/`ReportCoreDB`, `IEvidenceRepository`/`EvidenceObjectStore`) + **Async Queue** (`NotificationQueueBroker`, `NotificationWorker`) | `utility-tree`, `sketsa-iterasi-03`, `blueprint-arsitektur`, `pola-vault-dan-queue`, `05-sequence`, `06-activity`, `07-state-machine`, `08-deployment`, `03-repository-pattern` | `SP-03`, `TP-02`, `TP-03`, `RSK-02`, `NR-03`; **LULUS** (`100%` `50/50` tercatat, `10` masuk DLQ tepat `3x` retry, `/amanah/cek` `p95=15,26 ms`) | **Terverifikasi** |

---

## 2. Pelacakan 4 Use Case Inti (`UC-01` s.d. `UC-04`)

| ID | Nama Use Case | Aktor | Iterasi | Komponen Utama | ADR | Diagram Terkait |
|---|---|---|---|---|---|---|
| **`UC-01`** | Kirim Laporan (Terbuka/Rahasia/Anonim) & Unggah Bukti `≤ 10 MB` | Pelapor (`SH-01`) | Iterasi 1, 2, 3 | `ReportController`, `ReportService`, `EvidenceObjectStore`, `IdentityVaultDB`, `ReportCoreDB` | `ADR-001`, `ADR-002`, `ADR-003` | `context-diagram`, `01-use-case`, `05-sequence`, `06-activity`, `07-state-machine` |
| **`UC-02`** | Tentukan & Kelola Rute Disposisi (5 Jenis & 15 Kategori) | Admin (`SH-02`) | Iterasi 1 | `DispositionRuleEngine`, `IDispositionStrategy` | `ADR-001` | `01-use-case`, `02-class`, `06-activity`, `01-strategy-pattern` |
| **`UC-03`** | Buka & Tindak Lanjuti Laporan Mode Rahasia | Staf Unit (`SH-03`), Admin (`SH-02`) | Iterasi 2 | `AccessControlGuard`, `ReportDataService`, `IdentityVaultDB`, `AuditTrailLogger` | `ADR-002` | `01-use-case`, `02-class`, `05-sequence`, `02-protection-proxy` |
| **`UC-04`** | Lacak Status Tiket (`/amanah/cek`) & Notifikasi Asinkron | Pelapor (`SH-01`), Gateway Email/WA | Iterasi 3 | `ReportController`, `ReportCoreDB`, `NotificationQueueBroker`, `NotificationWorker`, `ExternalNotificationGateway` | `ADR-003` | `01-use-case`, `06-activity`, `07-state-machine`, `08-deployment`, `03-repository-pattern` |

---

## 3. Pelacakan Kendala (`CON-01`–`CON-04`) dan Concern (`CRN-01`–`CRN-03`)

| ID | Deskripsi Singkat | Iterasi | ADR | Cara Pemenuhan & Bukti |
|---|---|---|---|---|
| **`CON-01`** | Portal publik & `/amanah/cek` tanpa login SSO | Iterasi 3 | `ADR-003` | Endpoint `POST /api/reports` & `GET /api/amanah/cek/{ticket_code}` terbuka tanpa SSO memakai kode unik `AMANAH-XXXXXX`. |
| **`CON-02`** | Berkas bukti maks `10 MB` (`PDF, JPG, PNG, DOCX, MP4, MP3`) | Iterasi 1 | `ADR-001` | Validasi ketat pada `EvidenceObjectStore` (`10 MB`=`201`, `>10 MB`=`413`, `.exe`=`400` di uji `T28`). |
| **`CON-03`** | 3 mode privasi (`Terbuka`, `Rahasia`, `Anonim`) | Iterasi 2 | `ADR-002` | Pemisahan `IdentityVaultDB` + penyamaran `[RAHASIA-TERLINDUNGI]` bagi `UnitStaff`; mode `Anonim` `0` baris vault. |
| **`CON-04`** | Kapasitas tim TI internal (PDTI UMI) terbatas | Iterasi 1, 3 | `ADR-001`, `ADR-003` | Layered Modular Monolith pada 1 VM server PDTI (menolak *Microservices* berat; analisis biaya di `komponen-dan-cloud.md`). |
| **`CRN-01`** | Perubahan aturan kategori tidak boleh merusak UI formulir publik | Iterasi 1 | `ADR-001` | Isolasi aturan rute memakai *Strategy Pattern* pada `DispositionRuleEngine` (`0` baris berubah di `main.py`). |
| **`CRN-02`** | Data diri mode Rahasia tidak boleh bocor ke unit terlapor | Iterasi 2 | `ADR-002` | Gerbang satu pintu `AccessControlGuard` (*Protection Proxy*) + `IdentityVaultDB` + `AuditTrailLogger`. |
| **`CRN-03`** | Gangguan gateway Email/WA tidak boleh menggagalkan simpan tiket | Iterasi 3 | `ADR-003` | Antrean asinkron `NotificationQueueBroker` + `NotificationWorker` (*retry* `≤ 3x` + DLQ). |
