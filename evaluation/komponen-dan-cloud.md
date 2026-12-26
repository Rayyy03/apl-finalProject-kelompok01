# Detail Pelengkap Arsitektur: Tujuan Desain, Stakeholder, Kontrak Komponen, Pemetaan Cloud (Subbab 4.3) & Referensi IEEE

Dokumen ini menjadi acuan terpusat untuk bagian BAB I, BAB IV (Subbab 4.1.3 & 4.3), dan Daftar Pustaka IEEE pada laporan resmi `report/FinalProject_C4_Kelompok01_AMANAH-UMI.docx`.

---

## 1. Tujuan Desain (*Design Purpose* — Subbab 1.2)

| Aspek | Isian |
|---|---|
| **Tujuan Desain** | Merancang ulang struktur internal **Subsistem Pengelolaan Laporan Mode Rahasia, Aturan Disposisi Kategori, dan Antrean Notifikasi Tiket** pada layanan AMANAH UMI agar mudah dirawat (`QA-01`), aman dari kebocoran identitas pelapor (`QA-02`), dan andal mencatat tiket meski layanan notifikasi eksternal lambat (`QA-03`). |
| **Jenis Proyek** | **Perancangan Ulang Terfokus (*Brownfield / Focused Redesign*)** pada 1 subsistem inti dari portal AMANAH UMI (`https://umi.ac.id/amanah`) yang telah berjalan, tanpa mengubah alur akses publik bebas SSO (`CON-01`). |
| **Kedalaman Desain** | Sampai tingkat rancangan arsitektur menyeluruh (3 iterasi ADD 3.0, 4+1 Views / 19 diagram UML 2.5.1 & konseptual, 3 ADR, evaluasi ATAM) disertai **prototipe fungsional ringan** (`FastAPI + SQLite lokal`) untuk verifikasi empiris skenario kualitas (`T28`). |
| **Kriteria Keberhasilan** | Seluruh 3 target QA terbukti lulus pada uji aktual `T28`: (1) ubah aturan kategori `≤ 2 jam` & `0` baris ubah UI publik (`QA-01`), (2) `100%` masking Rahasia, `100%` blokir `HTTP 403` ke vault, audit log `< 200 ms` (`QA-02`), dan (3) `≥ 99,9%` dari 50 kiriman bersamaan tercatat, *retry* `≤ 3x` → DLQ, `/amanah/cek` `< 2 detik` (`QA-03`). |

---

## 2. Pemetaan Stakeholder & Power/Interest (Subbab 1.3)

| Kode & Stakeholder | Peran | Power | Interest | Kuadran | Concern Utama |
|---|---|---|---|---|---|
| **`SH-01` Pelapor (Mahasiswa, Dosen, Tendik, Publik)** | Pengirim laporan & pelacak kode tiket `/amanah/cek` tanpa login SSO | Rendah (R) | Tinggi (T) | *Keep Informed* | Formulir tetap mudah tanpa login SSO (`CON-01`), identitas mode *Rahasia* tidak bocor (`QA-02`), kode tiket cepat keluar dan terlacak `< 2 detik` (`QA-03`). |
| **`SH-02` Admin Pengelola AMANAH UMI** | Verifikator laporan, pemantau audit akses, dan penentu kebijakan rute disposisi | Tinggi (T) | Tinggi (T) | *Manage Closely* | Rute 15 kategori akurat dan cepat disesuaikan (`QA-01`), hanya Admin yang berhak membuka `IdentityVaultDB` disertai jejak `AuditTrailLogger` (`QA-02`). |
| **`SH-03` Staf Unit Kerja / Fakultas / Satgas PPKS** | Penerima disposisi dan penindak lanjut isi laporan sesuai kategori | Sedang–Tinggi (T) | Tinggi (T) | *Manage Closely* | Hanya menerima laporan relevan sesuai unitnya (`UC-02`), dapat menindaklanjuti isi laporan Rahasia secara objektif tanpa melihat PII pelapor (`[RAHASIA-TERLINDUNGI]`). |
| **`SH-04` Tim PDTI UMI (Pengembang & Operator TI)** | Pemelihara kode, basis data, server aplikasi, dan antrean notifikasi | Tinggi (T) | Tinggi (T) | *Manage Closely* | Arsitektur sederhana dalam 1 unit Modular Monolith hemat server/biaya (`CON-04`), ubah rute `≤ 2 jam` (`QA-01`), dan gangguan gateway Email/WA tidak menjatuhkan server utama (`QA-03`). |

---

## 3. Kontrak Komponen & Alokasi Cloud (Subbab 4.3)

### A. Daftar Komponen, Antarmuka Provided/Required, dan Node Deployment

| Komponen (`03-component`) | Antarmuka Disediakan (*Provided*) | Antarmuka Dibutuhkan (*Required*) | Node Deployment / Model Layanan |
|---|---|---|---|
| **`ReportControllerComponent`** | `IRestReportAPI` (4 endpoint HTTP JSON) | `IReportApplicationService`, `IReportAccessService` | `Server Aplikasi PDTI UMI` (IaaS VM Internal / PaaS Container) |
| **`ReportServiceComponent`** | `IReportApplicationService` (`submitReport`, `trackTicketPublic`) | `IDispositionStrategy`, `IReportRepository`, `IEvidenceRepository`, `IIdentityVaultStore`, `INotificationQueue` | `Server Aplikasi PDTI UMI` (Runtime Python 3 / FastAPI) |
| **`DispositionRuleEngineComponent`** | `IDispositionStrategy` (`resolveUnit`, `registerStrategy`) | *(Tidak bergantung ke luar; self-contained)* | `Server Aplikasi PDTI UMI` (Modul 1 Strategy Pattern) |
| **`AccessControlGuardComponent`** | `IReportAccessService` (`getReport`, `getIdentity`) | `IRealReportAccess`, `IAuditTrailLogger` | `Server Aplikasi PDTI UMI` (Modul 2 Protection Proxy) |
| **`ReportDataServiceComponent`** | `IRealReportAccess` (`getCoreReportOnly`, `getReport`, `getIdentity`) | `IReportRepository`, `IIdentityVaultStore` | `Server Aplikasi PDTI UMI` (RealSubject Modul 2) |
| **`NotificationQueueComponent`** | `INotificationQueue` (`enqueue`, `dequeue`, `moveToDlq`) | `ISmtpWhatsAppAPI` | `Server Aplikasi PDTI UMI` (Background Worker Pool) |
| **`ReportCoreDBComponent` & `AuditTrailLoggerComponent`** | `IReportRepository`, `IAuditTrailLogger` | *(Local I/O / Managed DB)* | `Server Aplikasi PDTI UMI` (SQLite WAL prototipe → PostgreSQL produksi) |
| **`IdentityVaultComponent` & `EvidenceObjectStoreComponent`** | `IIdentityVaultStore`, `IEvidenceRepository` | *(Isolated Storage I/O)* | `Server Aplikasi PDTI UMI` (Schema/DB terisolasi & MinIO/S3 Object Storage) |
| **`ExternalMessagingService`** | `ISmtpWhatsAppAPI` | *(Eksternal)* | `Server Eksternal` (SaaS Email SMTP Kampus & WhatsApp Business API) |

### B. Evaluasi Model Layanan Cloud (IaaS vs PaaS vs SaaS), Biaya, Keamanan & Operasi

| Aspek | Pilihan & Analisis untuk PDTI UMI (`CON-04`) |
|---|---|
| **Perbandingan & Model Penerapan Cloud** | **Hybrid Private-Cloud Ringan (IaaS On-Premise PDTI + SaaS Eksternal):** (1) **IaaS VM Internal PDTI** dipilih sebagai host utama Modular Monolith (`FastAPI` + Worker) dan penyimpanan terisolasi (`PostgreSQL` untuk Core/Vault/Audit serta `MinIO` kompatibel S3 untuk bukti `≤ 10 MB`) guna menjamin kedaulatan data pengaduan sensitif kampus; (2) **PaaS** (*managed container/DB*) menjadi opsi migrasi bertahap tanpa ubah kode domain berkat *Repository Pattern*; (3) **SaaS** hanya digunakan pada kanal pengiriman pesan eksternal (SMTP Email & WhatsApp API) yang terisolasi di balik antrean asinkron (`ADR-003`). |
| **Dampak Kualitas & Biaya** | Mempertahankan 1 VM Modular Monolith + penyimpanan objek terpisah menekan biaya infrastruktur hingga jauh lebih rendah dibanding klaster *Microservices* (`CON-04`), sekaligus tetap memenuhi `QA-01` (deploy cepat tanpa sentuh UI), `QA-02` (isolasi logis/fisik `IdentityVaultDB`), dan `QA-03` (antrean non-blocking menjaga pencatatan tiket `100%` stabil). |
| **Keamanan & Operasi** | Enkripsi transit **HTTPS/TLS 1.3** pada jalur publik dan SMTP/WA; pemisahan kredensial akses *read/write* khusus `AccessControlGuard` terhadap `IdentityVaultDB`; tabel `audit_logs` berizin *INSERT-only* (tanpa `UPDATE`/`DELETE`); *backup* harian otomatis terpisah antara DB inti (kecil karena `0%` BLOB) dan *bucket* berkas bukti; serta pemantauan metrik antrean DLQ dan *health-check* endpoint oleh tim PDTI. |

---

## 4. Daftar Pustaka Terpusat (Format IEEE — `[1]` s.d. `[6]`)

1. `[1]` H. Cervantes and R. Kazman, *Designing Software Architectures: A Practical Approach*. Boston, MA, USA: Addison-Wesley, 2016.
2. `[2]` L. Bass, P. Clements, and R. Kazman, *Software Architecture in Practice*, 4th ed. Boston, MA, USA: Addison-Wesley, 2021.
3. `[3]` ISO/IEC, *Systems and Software Engineering — Systems and Software Quality Requirements and Evaluation (SQuaRE) — System and Software Quality Models*, ISO/IEC 25010:2011, 2011.
4. `[4]` M. Richards and N. Ford, *Fundamentals of Software Architecture: An Engineering Approach*. Sebastopol, CA, USA: O'Reilly Media, 2020.
5. `[5]` G. Hohpe and B. Woolf, *Enterprise Integration Patterns: Designing, Building, and Deploying Messaging Solutions*. Boston, MA, USA: Addison-Wesley, 2003.
6. `[6]` Object Management Group (OMG), *OMG Unified Modeling Language (OMG UML), Version 2.5.1*, Formal Specification, Dec. 2017. [Online]. Available: https://www.omg.org/spec/UML/2.5.1
7. `[7]` E. Gamma, R. Helm, R. Johnson, and J. Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*. Reading, MA, USA: Addison-Wesley, 1994.
