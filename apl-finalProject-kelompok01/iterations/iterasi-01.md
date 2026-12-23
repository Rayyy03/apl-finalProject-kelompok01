# ADD 3.0 — Iterasi 1: Struktur Awal, Aturan Disposisi Kategori, dan Penyimpanan Bukti

- **Metode:** Attribute-Driven Design (ADD) 3.0 — Langkah 2 s.d. 7
- **Driver Utama:** `QA-01` (H, M), `UC-01`, `UC-02`, `CON-02`, `CON-04`, `CRN-01`
- **Keputusan Tercatat:** [`ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)

---

## Langkah 2: Tujuan Iterasi & Pemilihan Driver

**Tujuan:** Menentukan kerangka awal subsistem AMANAH UMI, memisahkan aturan pemetaan 5 jenis & 15 kategori ke unit tujuan agar mudah diubah tanpa menyentuh formulir publik, serta memisahkan penyimpanan file bukti (`≤ 10 MB`) dari basis data utama.

| ID | Jenis | Ringkasan Driver | Prioritas |
|---|---|---|---|
| `UC-01` | Fungsional | Pelapor mengirim laporan (memilih jenis, kategori, privasi, kronologi) dan mengunggah bukti `≤ 10 MB` hingga mendapat kode tiket `AMANAH-XXXXXX`. | Utama |
| `UC-02` | Fungsional | Sistem memetakan 5 jenis laporan & 15 kategori ke unit tujuan disposisi yang tepat. | Utama |
| `QA-01` | Kualitas (*Maintainability — Modularity & Modifiability*) | **Sumber:** Tim Pengembang/PDTI. **Stimulus:** Perubahan aturan pemetaan 15 kategori ke unit tujuan. **Artefak:** `DispositionRuleEngine`. **Lingkungan:** Pemeliharaan rutin. **Respons:** Aturan baru berlaku tanpa mengubah tampilan formulir publik. **Ukuran:** Selesai `≤ 2 jam`, `0` *downtime* formulir publik. | **(H, M)** |
| `CON-02` | Kendala | Format berkas bukti terbatas (`PDF, JPG, PNG, DOCX, MP4, MP3`) maksimal `10 MB`. | Wajib |
| `CON-04` | Kendala | Tim PDTI terbatas → arsitektur harus sederhana dan hemat biaya. | Wajib |
| `CRN-01` | Concern | Perubahan aturan kategori tidak boleh merusak tampilan/alur formulir publik. | Kritis |

---

## Langkah 3: Elemen Sistem yang Disempurnakan

Pada Iterasi 1, elemen yang dipecah adalah **keseluruhan subsistem fokus AMANAH UMI** menjadi 3 lapisan (Presentasi/API, Logika Aplikasi & Modul, dan Penyimpanan Data), dengan pendalaman pada modul disposisi (`DispositionRuleEngine`) dan penyimpanan berkas (`EvidenceObjectStore`).

---

## Langkah 4: Pemilihan Konsep Desain (Minimal 2 Alternatif per Driver)

### A. Gaya Arsitektur & Pemisahan Aturan Rute (`QA-01`, `CON-04`, `CRN-01`)

| Alternatif | Evaluasi | Keputusan |
|---|---|---|
| **Alternatif A — Percabangan `if-else` di `ReportController`** | Mengubah 1 unit tujuan memaksa edit kode formulir publik; rawan merusak fitur lain. | Ditolak |
| **Alternatif B — *Microservices* Penuh** | Terlalu rumit dan butuh banyak server; tidak sesuai kapasitas tim PDTI (`CON-04`). | Ditolak |
| **Alternatif C — Modular Monolith Berlapis + *Strategy Pattern*** | Satu aplikasi rapi dengan 3 modul terpisah. Aturan 15 kategori dipisahkan ke kelas strategi (`IDispositionStrategy`) sehingga ubah aturan cukup `≤ 2 jam` tanpa sentuh UI publik. | **Dipilih** |

### B. Penyimpanan Berkas Bukti ≤ 10 MB (`CON-02`, `UC-01`)

| Alternatif | Evaluasi | Keputusan |
|---|---|---|
| **Alternatif A — Simpan BLOB di Basis Data Utama** | Basis data cepat penuh dan memperlambat pencarian kode tiket. | Ditolak |
| **Alternatif B — Penyimpanan Berkas Terpisah (*Object Storage*) via *Repository Pattern*** | Validasi format & ukuran `≤ 10 MB` dilakukan di `EvidenceObjectStore` (`IEvidenceRepository`); `ReportCoreDB` hanya menyimpan informasi ringkas file. | **Dipilih** |

---

## Langkah 5: Instansiasi Elemen, Tanggung Jawab, dan Antarmuka

| Elemen | Pola / Peran | Tanggung Jawab | Antarmuka Utama |
|---|---|---|---|
| `ReportController` | Presentation / API | Menerima data formulir publik dan mengembalikan kode tiket `AMANAH-XXXXXX`. | `POST /api/reports` |
| `ReportService` | Pengatur Alur (*Application Service*) | Menghubungkan penyimpanan bukti, penentuan rute disposisi, penyimpanan laporan, privasi (Iterasi 2), dan antrean notifikasi (Iterasi 3). | `submitReport(dto)` |
| `DispositionRuleEngine` | Context (*Strategy Pattern*) | Memilih strategi rute yang sesuai untuk menentukan unit tujuan. | `resolveUnit(reportType, category)` |
| `IDispositionStrategy` | Interface (*Strategy Pattern*) | Diimplementasikan oleh `SensitiveRoutingStrategy`, `AcademicRoutingStrategy`, dan `GeneralRoutingStrategy`. | `supports(category)`, `getTargetUnit()` |
| `IEvidenceRepository` / `EvidenceObjectStore` | *Repository Pattern* | Validasi format & ukuran `≤ 10 MB` lalu menyimpan file bukti di luar basis data utama. | `saveFile(file)`, `deleteFile(key)` |
| `IReportRepository` / `ReportCoreDB` | Repository + Basis Data Utama | Menyimpan isi laporan, metadata bukti, unit tujuan, dan status tiket. | `saveReport(report)`, `findByTicket(code)` |

---

## Langkah 6: Sketsa View & Pencatatan Keputusan

```text
[Pelapor] --(POST /api/reports)--> [ReportController]
                                          |
                                          v
                                   [ReportService]
                           /              |              \
                          v               v               v
              [DispositionRuleEngine] [ReportCoreDB] [EvidenceObjectStore]
              (IDispositionStrategy)  (Data Tiket)   (File Bukti <= 10 MB)
               - SensitiveRoutingStrategy
               - AcademicRoutingStrategy
               - GeneralRoutingStrategy
```

- **Keputusan:** [`adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)
- **Target Diagram (Tahap 3):** Diagram Gaya Arsitektur (Modular Monolith), Package Diagram, Class Diagram, dan Diagram Kelas Strategy Pattern.

---

## Langkah 7: Analisis Desain & Status Driver

| Driver | Status Setelah Iterasi 1 | Tindak Lanjut |
|---|---|---|
| `QA-01`, `UC-02`, `CON-02`, `CON-04`, `CRN-01` | Terpenuhi secara desain *(menunggu tes aktual `T28`)* | Diuji pada Tahap 2 (`prototype/`). |
| `UC-01` | Sebagian terpenuhi | Lanjut pemisahan data diri mode Rahasia di **Iterasi 2** dan notifikasi tiket di **Iterasi 3**. |
| `QA-02`, `UC-03` | Belum ditangani | Fokus utama **Iterasi 2**. |
| `QA-03`, `UC-04` | Belum ditangani | Fokus utama **Iterasi 3**. |
