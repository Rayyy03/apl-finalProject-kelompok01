# ADD 3.0 — Iterasi 2: Proteksi Identitas Mode Rahasia, Identity Vault, dan Audit Log

- **Metode:** Attribute-Driven Design (ADD) 3.0 — Langkah 2 s.d. 7
- **Driver Utama:** `QA-02` (H, H), `UC-03`, `CON-03`, `CRN-02`
- **Keputusan Tercatat:** [`ADR-002`](../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md)

---

## Langkah 2: Tujuan Iterasi & Pemilihan Driver

**Tujuan:** Melindungi data diri pelapor mode **Rahasia** agar tidak bocor saat laporan dibuka oleh Staf Unit, memblokir akses langsung ke penyimpanan identitas (`HTTP 403`), dan mencatat setiap akses ke *audit log* dalam `< 200 ms`.

| ID | Jenis | Ringkasan Driver | Prioritas |
|---|---|---|---|
| `UC-03` | Fungsional | Staf Unit membuka dan menindaklanjuti laporan yang masuk ke unitnya, sedangkan Admin dapat memverifikasi data lengkap sesuai wewenang. | Utama |
| `QA-02` | Kualitas (*Security — Confidentiality, Integrity, Accountability*) | **Sumber:** Staf Unit atau pihak tidak berwenang. **Stimulus:** Membuka detail laporan mode *Rahasia* atau mengakses langsung data identitas. **Artefak:** `AccessControlGuard`, `IdentityVaultDB`, `AuditTrailLogger`. **Lingkungan:** Operasi normal. **Respons:** Identitas disamarkan menjadi `[RAHASIA-TERLINDUNGI]` bagi Staf Unit; akses langsung ke *vault* ditolak `HTTP 403`; kejadian tercatat di *audit log*. **Ukuran:** `100%` penyamaran, `100%` penolakan `HTTP 403`, waktu catat audit `< 200 ms`. | **(H, H)** |
| `CON-03` | Kendala | Sistem wajib mendukung 3 mode privasi (`Terbuka`, `Rahasia`, `Anonim`); mode `Rahasia` tidak boleh menampilkan identitas ke unit terlapor. | Wajib |
| `CRN-02` | Concern | Mencegah kebocoran data diri lewat respons API atau kueri basis data. | Kritis |

---

## Langkah 3: Elemen Sistem yang Disempurnakan

Menyempurnakan jalur simpan identitas pada `ReportService` (memisah data pribadi keluar dari `ReportCoreDB`) serta menambahkan gerbang pengaman baca data laporan sebelum `ReportDataService`.

---

## Langkah 4: Pemilihan Konsep Desain (Minimal 2 Alternatif per Driver)

### A. Penyimpanan Data Identitas Pelapor (`QA-02`, `CON-03`)

| Alternatif | Evaluasi | Keputusan |
|---|---|---|
| **Alternatif A — Satu Tabel + Sembunyikan di Tampilan Web (UI)** | Data diri asli tetap terkirim di respons API browser; mudah dibaca Staf Unit (`QA-02` gagal). | Ditolak |
| **Alternatif B — Basis Data Identitas Terpisah (`IdentityVaultDB`)** | Data diri disimpan terpisah dari `ReportCoreDB` dan hanya dihubungkan kode acak `identity_ref_id`. Mode `Anonim` tidak menyimpan data diri sama sekali. | **Dipilih** |

### B. Penegakan Hak Akses, Penyamaran, dan Audit Log (`QA-02`, `CRN-02`)

| Alternatif | Evaluasi | Keputusan |
|---|---|---|
| **Alternatif A — Pengecekan Tersebar di Tiap Endpoint** | Rawan lupa pasang filter di salah satu endpoint dan susah diaudit. | Ditolak |
| **Alternatif B — *Protection Proxy Pattern* (`AccessControlGuard`) + `AuditTrailLogger`** | Satu pintu pengecekan terpusat sebelum data laporan dibuka. Menjamin `100%` *masking* `[RAHASIA-TERLINDUNGI]`, blokir `HTTP 403` ke *vault*, dan penulisan log cepat `< 200 ms`. | **Dipilih** |

---

## Langkah 5: Instansiasi Elemen, Tanggung Jawab, dan Antarmuka

| Elemen | Pola / Peran | Tanggung Jawab | Antarmuka Utama |
|---|---|---|---|
| `IReportAccessService` | Subject Interface (*Protection Proxy*) | Kontrak bersama untuk membaca detail laporan dan data identitas. | `getReport(ticketCode, role)`, `getIdentity(refId, role)` |
| `AccessControlGuard` | Protection Proxy | Memeriksa peran (`Admin`, `UnitStaff`, `Public`), menyamarkan identitas mode *Rahasia* menjadi `[RAHASIA-TERLINDUNGI]` untuk `UnitStaff`, menolak akses ilegal ke *vault* dengan `HTTP 403`, lalu memanggil `AuditTrailLogger`. | Mengimplementasikan `IReportAccessService` |
| `ReportDataService` | RealSubject | Membaca data laporan dari `ReportCoreDB` dan (khusus `Admin`) membaca data diri dari `IdentityVaultDB`. | Mengimplementasikan `IReportAccessService` |
| `IdentityVaultDB` | Penyimpanan Identitas Terpisah | Menyimpan data diri pelapor terpisah dari isi laporan. | `saveIdentity(data)`, `findIdentity(refId)` |
| `AuditTrailLogger` | Pencatat Log Audit | Menulis log akses/penolakan secara *append-only* (hanya tambah, tidak bisa diubah) dengan catatan waktu proses (`latency_ms`). | `logAccess(role, ticketCode, action, decision)` |

---

## Langkah 6: Sketsa View & Pencatatan Keputusan

```text
[Staf Unit / Admin] --(GET /api/reports/{ticket} atau /api/vault/{id})-->
           +---------------------------------------------+
           |      AccessControlGuard (Proxy)             |
           |  - UnitStaff + Rahasia -> [RAHASIA-TERLINDUNGI]
           |  - UnitStaff -> Vault  -> HTTP 403          |
           |  - Catat ke AuditTrailLogger (< 200 ms)     |
           +-------------+------------------+------------+
                         |                  |
                         v                  v
               [ReportDataService]  [AuditTrailLogger]
                 /            \
                v              v
         [ReportCoreDB]  [IdentityVaultDB]
                         (Hanya Admin)
```

- **Keputusan:** [`adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md`](../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md)
- **Target Diagram (Tahap 3):** Sequence Diagram Akses Mode Rahasia, Component Diagram, dan Diagram Kelas Protection Proxy Pattern.

---

## Langkah 7: Analisis Desain & Status Driver

| Driver | Status Setelah Iterasi 2 | Tindak Lanjut |
|---|---|---|
| `QA-02`, `UC-03`, `CON-03`, `CRN-02` | Terpenuhi secara desain *(menunggu tes aktual `T28`)* | Diuji pada Tahap 2 (`prototype/`). |
| `QA-03`, `UC-04`, `CON-01`, `CRN-03` | Belum ditangani | Fokus utama **Iterasi 3**. |
