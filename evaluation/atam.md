# Evaluasi Arsitektur — ATAM (*Architecture Tradeoff Analysis Method*)

## 1. Metadata & Ruang Lingkup Evaluasi

| Aspek | Isian |
|---|---|
| **Metode dan Alasan** | **ATAM (*Architecture Tradeoff Analysis Method*)** — dipilih karena paling tepat mengevaluasi kesesuaian keputusan arsitektur terhadap beberapa atribut kualitas yang saling berkompromi (`QA-01` *Maintainability*, `QA-02` *Security*, `QA-03` *Reliability/Performance*) melalui pemetaan *Sensitivity Point*, *Trade-off Point*, *Risk*, dan *Non-Risk* [2]. |
| **Ruang Lingkup** | Subsistem Fokus AMANAH UMI: Modul Disposisi Kategori (`DispositionRuleEngine`), Proteksi Mode Rahasia (`AccessControlGuard` + `IdentityVaultDB` + `AuditTrailLogger`), dan Penyimpanan Bukti serta Antrean Notifikasi (`EvidenceObjectStore` + `NotificationQueueBroker` + `NotificationWorker`). |
| **Peserta / Tanggal** | Tim Evaluator Internal Kelompok 01 Kelas C4: `A1` Muhammad Widyadhana Rafi Putra (`13020240108`) & `A2` Abrar Raynaldo Arifuddin (`13020240101`) \| **25–26 Desember 2026**. |
| **Artefak Desain yang Dinilai** | Catatan 3 Iterasi ADD 3.0 (`iterations/`), 3 ADR (`ADR-001`–`ADR-003`), 19 diagram (`diagrams/`), serta kode prototipe & hasil uji aktual `T28` (`prototype/`, `evidence/hasil-pengujian/`). |

---

## 2. Ringkasan 3 Pendekatan Arsitektur yang Dievaluasi

1. **Modular Monolith + Strategy Pattern + Penyimpanan Berkas Terpisah (`ADR-001`):** Memisahkan aturan rute 15 kategori pada `DispositionRuleEngine` (`IDispositionStrategy`) dan berkas bukti `≤ 10 MB` ke `EvidenceObjectStore` (`IEvidenceRepository` — murni *Repository Pattern*).
2. **Protection Proxy + Identity Vault + Audit Log (`ADR-002`):** Memisahkan PII pelapor ke `IdentityVaultDB`, memaksa seluruh akses baca melewati `AccessControlGuard` (penyamaran `[RAHASIA-TERLINDUNGI]` + tolak `HTTP 403`), dan mencatat jejak akses ke `AuditTrailLogger`.
3. **Antrean Pesan Asinkron + Indeks Unik Tiket (`ADR-003`):** Memisahkan pencatatan tiket dari pengiriman Email/WA melalui `NotificationQueueBroker` & `NotificationWorker` (*retry* `≤ 3x` + DLQ) serta memasang `UNIQUE INDEX` pada `ticket_code` untuk `/amanah/cek`.

---

## 3. Evaluasi & Bukti Pengujian Aktual (`T28` — Windows 11, Python 3.14.10)

Pengujian aktual dijalankan mandiri pada laptop Windows 11 (`Python 3.14.10`, UTC `2026-12-25T16:38:10Z`); bukti tangkapan layar terminal dan log JSON tersimpan pada [`../evidence/hasil-pengujian/ss-05-hasil-uji-t28-windows11.png`](../evidence/hasil-pengujian/ss-05-hasil-uji-t28-windows11.png) dan [`hasil-uji-t28.json`](../evidence/hasil-pengujian/hasil-uji-t28.json).

| ID QA | Prioritas | Target Skenario (ISO/IEC 25010) | Metode & Bukti Uji (`T28`) | Hasil Aktual (Windows 11) | Status |
|---|---|---|---|---|---|
| **`QA-01`** (*Maintainability*) | **(H, M)** | Ubah aturan pemetaan 15 kategori di `DispositionRuleEngine` `≤ 2 jam`, `0` baris berubah di Controller publik, `0s` *downtime*. | Prototipe & uji otomatis `test_qa01_maintainability_strategy()` (`run_tests.py`) | **LULUS:** +`7` baris kelas strategi baru (ubah rute *Dakwah* ke LDPK), **`0` baris** berubah di `main.py`, `0s` *downtime* (`16/16` kategori valid). | **Terverifikasi** |
| **`QA-02`** (*Security*) | **(H, H)** | Mode Rahasia `100%` `[RAHASIA-TERLINDUNGI]` bagi `UnitStaff`, akses langsung vault ditolak `HTTP 403`, audit log `< 200 ms`. | Prototipe & uji otomatis `test_qa02_security_proxy_vault()` (`10` laporan Rahasia + `10` uji bypass vault) | **LULUS:** `100,0%` masking (`10/10`, `0` bocor PII, `0` kolom PII di `ReportCoreDB`); `100,0%` ditolak `HTTP 403` (`10/10`); latensi audit rata-rata **`11,575 ms`**, p95 **`19,395 ms`**, maks **`35,468 ms`**. | **Terverifikasi** |
| **`QA-03`** (*Reliability & Time Behaviour*) | **(H, H)** | `50` kiriman laporan + bukti `≤ 10 MB` bersamaan tercatat `≥ 99,9%` saat gateway lambat/gagal; *retry* `≤ 3x` → DLQ; `/amanah/cek` `< 2 detik`. | Uji beban konkuren `50` kiriman (`ThreadPoolExecutor`) + simulasi gateway lambat/gagal + uji batas file (`10 MB`, `> 10 MB`, `.exe`) | **LULUS:** **`100,0%`** (`50/50`) tiket tercatat (p95 kirim `220,819 ms`); `40` notifikasi terkirim + `10` gagal permanen masuk DLQ tepat setelah **`3x`** percobaan; validasi file `10 MB`=`201`, `>10 MB`=`413`, `.exe`=`400` (`0` BLOB di DB); `/amanah/cek` rata-rata **`4,228 ms`**, p95 **`15,257 ms`**, maks **`29,538 ms`**. | **Terverifikasi** |

---

## 4. Titik Sensitivitas (*Sensitivity Points*) dan Kompromi (*Trade-off Points*)

| ID | Jenis | Elemen / Keputusan | Dampak Kualitas & Penjelasan |
|---|---|---|---|
| **`SP-01`** | *Sensitivity* | Isolasi kelas strategi di `DispositionRuleEngine` (`IDispositionStrategy`) | Sangat menentukan `QA-01`: memindahkan logika kategori kembali ke `ReportController` akan merusak modularitas dan waktu ubah `≤ 2 jam`. |
| **`SP-02`** | *Sensitivity* | Posisi tunggal `AccessControlGuard` dan skema *append-only* `AuditTrailLogger` | Sangat menentukan `QA-02`: satu saja jalur baca yang melewati proxy dapat membocorkan PII; skema log yang berat dapat melampaui batas `< 200 ms`. |
| **`SP-03`** | *Sensitivity* | Batas *retry* (`MAX_RETRIES = 3`) pada `NotificationWorker` & `UNIQUE INDEX` `ticket_code` | Sangat menentukan `QA-03`: tanpa batas *retry*, pesan rusak menyumbat antrean; tanpa indeks unik & pemisahan BLOB, `/amanah/cek` melambat. |
| **`TP-01`** | *Trade-off* | Proteksi lewat `AccessControlGuard` + `IdentityVaultDB` + `AuditTrailLogger` (`ADR-002`) | **Menaikkan *Security* (`QA-02`)**, sedikit menambah latensi baca internal (*Performance*). Mitigasi: `UnitStaff` langsung mendapat teks tersamar tanpa membaca Vault (`p95 audit 19,40 ms`). |
| **`TP-02`** | *Trade-off* | Antrean notifikasi asinkron (`ADR-003`) | **Menaikkan *Reliability* simpan tiket (`100%` pada 50 kiriman)**, dengan jeda beberapa detik pada pengiriman Email/WA (*Eventual Delivery*). Mitigasi: kode `AMANAH-XXXXXX` tetap tampil instan di layar konfirmasi. |
| **`TP-03`** | *Trade-off* | Pemisahan berkas bukti `≤ 10 MB` ke `EvidenceObjectStore` (`ADR-001`) | **Menaikkan *Maintainability* & kecepatan DB (`QA-01`, `QA-03`)**, tetapi penyimpanan menjadi 2 langkah terpisah (tidak 1 transaksi tunggal). Mitigasi: kompensasi `deleteFile()` otomatis jika simpan ke `ReportCoreDB` gagal. |

---

## 5. Risiko (*Risks*) dan Non-Risiko (*Non-Risks*)

| ID | Jenis | Pernyataan | Status & Mitigasi |
|---|---|---|---|
| **`RSK-01`** | **Risiko** | Metadata pribadi (nama penulis DOCX/PDF atau GPS foto JPG) dapat terbawa di dalam berkas bukti pada mode *Rahasia/Anonim*. | **Risiko Tersisa:** Direkomendasikan penambahan pembersih metadata (*EXIF/document scrubber*) pada tahap produksi BAB VI. |
| **`RSK-02`** | **Risiko** | Pesan gagal menumpuk di *Dead-Letter Queue* (DLQ) jika gateway Email/WA kampus mati berkepanjangan. | **Mitigasi:** Menyediakan pemantauan jumlah DLQ dan mekanisme kirim ulang (*replay*) bagi pengelola/PDTI setelah gateway pulih. |
| **`RSK-03`** | **Risiko** | Pengembang baru memanggil `IdentityVaultDB` langsung tanpa melewati `AccessControlGuard`. | **Mitigasi:** Aturan *code review*, batas partisi modul pada gaya Modular Monolith, dan tes regresi otomatis `HTTP 403` (`T28`). |
| **`NR-01`** | **Non-Risiko** | Pemilihan **Layered Modular Monolith** dinilai memadai untuk kapasitas tim PDTI UMI (`CON-04`) dan skala trafik kampus pada kondisi saat ini. | **Memadai:** Terbukti mudah dijalankan dalam 1 proses FastAPI + SQLite lokal tanpa kompleksitas *Microservices*, dengan pemisahan 3 modul bersih. |
| **`NR-02`** | **Non-Risiko** | Pemisahan kolom PII (`0` kolom PII di `ReportCoreDB`) & penyamaran langsung pada `AccessControlGuard` memadai untuk memenuhi `QA-02` tanpa memerlukan layanan IAM eksternal berat. | **Memadai:** Terbukti pada uji `T28` (`100%` masking, `100%` HTTP 403, audit `p95 19,40 ms < 200 ms`). |
| **`NR-03`** | **Non-Risiko** | Penggunaan `UNIQUE INDEX` pada `ticket_code` dan pemisahan file bukti `≤ 10 MB` ke `EvidenceObjectStore` memadai untuk menjaga latensi `/amanah/cek` jauh di bawah batas `< 2 detik`. | **Memadai:** Terbukti pada uji `T28` (`p95 15,26 ms`, lebih dari 130x lebih cepat dari target `2.000 ms`). |

---

## 6. Keterbatasan Evaluasi

Evaluasi ATAM ini menggunakan versi terfokus untuk lingkungan akademik (peserta internal Kelompok 01 tanpa sesi *stakeholder* lintas biro formal serta belum mencakup uji penetrasi server produksi `umi.ac.id` maupun uji ketahanan jaringan SMTP/WhatsApp produksi 24/7). Untuk mengatasi keterbatasan tersebut, seluruh klaim terukur pada `QA-01`, `QA-02`, dan `QA-03` telah diverifikasi melalui eksekusi prototipe nyata (`T28`) dengan simulasi gangguan gateway dan pengujian batas ukuran berkas secara terprogram.
