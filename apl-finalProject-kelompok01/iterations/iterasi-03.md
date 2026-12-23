# ADD 3.0 — Iterasi 3: Antrean Notifikasi Asinkron dan Pelacakan Tiket Cepat

- **Metode:** Attribute-Driven Design (ADD) 3.0 — Langkah 2 s.d. 7
- **Driver Utama:** `QA-03` (H, H), `UC-01`, `UC-04`, `CON-01`, `CRN-03`
- **Keputusan Tercatat:** [`ADR-003`](../adr/ADR-003-antrean-notifikasi-asinkron.md)

---

## Langkah 2: Tujuan Iterasi & Pemilihan Driver

**Tujuan:** Menjamin pencatatan tiket tetap andal (`≥ 99,9%`) saat 50 laporan + bukti `≤ 10 MB` masuk bersamaan meski layanan Email/WhatsApp sedang lambat atau gagal, menerapkan coba ulang otomatis (`retry ≤ 3x`), dan menjaga cek tiket `/amanah/cek` tetap `< 2 detik`.

| ID | Jenis | Ringkasan Driver | Prioritas |
|---|---|---|---|
| `UC-04` | Fungsional | Pelapor melacak status tiket di `/amanah/cek` tanpa login SSO, serta menerima notifikasi kode tiket/perubahan status via Email/WhatsApp (khusus non-anonim). | Utama |
| `QA-03` | Kualitas (*Reliability — Fault Tolerance & Recoverability* + *Performance*) | **Sumber:** 50 pelapor bersamaan. **Stimulus:** Mengirim 50 laporan + bukti `≤ 10 MB` secara bersamaan saat gateway Email/WA lambat/gagal, lalu mengecek status di `/amanah/cek`. **Artefak:** `NotificationQueueBroker`, `NotificationWorker`, `ReportCoreDB`. **Lingkungan:** Beban ramai dan gangguan layanan eksternal. **Respons:** Tiket tetap tersimpan tanpa menunggu gateway; notifikasi masuk antrean dengan *retry* `≤ 3x`; `/amanah/cek` membaca indeks unik tiket. **Ukuran:** `≥ 99,9%` tiket tercatat, *retry* `≤ 3x`, cek tiket `< 2 detik`. | **(H, H)** |
| `CON-01` | Kendala | Formulir publik dan `/amanah/cek` dapat diakses tanpa login SSO. | Wajib |
| `CRN-03` | Concern | Gangguan gateway Email/WA eksternal tidak boleh menggagalkan pencatatan tiket. | Kritis |

---

## Langkah 3: Elemen Sistem yang Disempurnakan

Menambahkan komponen antrean notifikasi di belakang `ReportService` (`NotificationQueueBroker` dan `NotificationWorker`) serta mempercepat jalur baca `/amanah/cek` di `ReportController` dan `ReportCoreDB`.

---

## Langkah 4: Pemilihan Konsep Desain (Minimal 2 Alternatif per Driver)

### A. Pengiriman Notifikasi Email/WA (`QA-03`, `CRN-03`)

| Alternatif | Evaluasi | Keputusan |
|---|---|---|
| **Alternatif A — Kirim Langsung (Sinkron)** | Jika gateway Email/WA lambat/mati, proses simpan laporan ikut macet saat 50 kiriman bersamaan (`QA-03` gagal). | Ditolak |
| **Alternatif B — Jadwal *Cron* Tiap 5–10 Menit** | Salinan kode tiket terlambat diterima pelapor dan membebani basis data dengan pengecekan berulang. | Ditolak |
| **Alternatif C — Antrean Pesan Asinkron (*Producer–Consumer*) + *Retry* ≤ 3x & DLQ** | Simpan tiket selesai langsung; notifikasi dikirim di latar belakang oleh `NotificationWorker` dengan coba ulang maks 3x lalu masuk DLQ jika gagal permanen. | **Dipilih** |

### B. Kecepatan Cek Tiket `/amanah/cek` (`QA-03`, `UC-04`, `CON-01`)

| Alternatif | Evaluasi | Keputusan |
|---|---|---|
| **Alternatif A — Kueri Gabungan Semua Tabel (Termasuk Vault & File)** | Lambat dan berisiko membuka data identitas ke halaman publik. | Ditolak |
| **Alternatif B — Pencarian Langsung Memakai Indeks Unik `ticket_code`** | Hanya membaca status & lini masa publik dari `ReportCoreDB` tanpa menyentuh `IdentityVaultDB` atau file bukti → respons `< 2 detik`. | **Dipilih** |

---

## Langkah 5: Instansiasi Elemen, Tanggung Jawab, dan Antarmuka

| Elemen | Pola / Peran | Tanggung Jawab | Antarmuka Utama |
|---|---|---|---|
| `NotificationQueueBroker` | Antrean Pesan (*Producer–Consumer*) | Menampung tugas kirim notifikasi tiket agar tidak memblokir simpan laporan, dan menyimpan daftar pesan gagal permanen (DLQ). | `enqueue(event)`, `dequeue()`, `moveToDlq(msg)` |
| `NotificationWorker` | Pekerja Latar Belakang | Mengambil pesan dari antrean, mengirim ke gateway, dan mencoba ulang otomatis maksimal `3x` jika gagal. | `processNext()` |
| `ExternalNotificationGateway` | Adaptor Sistem Luar | Penghubung ke layanan Email/WhatsApp eksternal dengan batas waktu tunggu (*timeout*). | `send(channel, target, message)` |
| `ReportController` (`/amanah/cek`) | Public Read Path | Mengembalikan status & unit penangan berdasarkan `ticket_code` terindeks tanpa menampilkan identitas pelapor. | `GET /api/amanah/cek/{ticket_code}` |

---

## Langkah 6: Sketsa View & Pencatatan Keputusan

```text
[ReportService] --(1. Simpan tiket)--> [ReportCoreDB (UNIQUE ticket_code)]
       |
       +--(2. Masukkan tugas)--> [NotificationQueueBroker]
                                         |
                                         v
                                 [NotificationWorker] --(gagal > 3x)--> [DLQ]
                                         | (retry <= 3x)
                                         v
                            [ExternalNotificationGateway]
                                  (Email / WhatsApp)

[Pelapor] --(GET /api/amanah/cek/{ticket})--> [ReportController] --> [ReportCoreDB] (< 2 detik)
```

- **Keputusan:** [`adr/ADR-003-antrean-notifikasi-asinkron.md`](../adr/ADR-003-antrean-notifikasi-asinkron.md)
- **Target Diagram (Tahap 3):** Diagram Pola Arsitektur, Blueprint Arsitektur, Sequence Diagram Antrean, State Machine Siklus Tiket, Deployment Diagram, dan Diagram Kelas Repository & Antrean.

---

## Langkah 7: Analisis Desain Akhir (Akhir 3 Iterasi ADD 3.0)

| Driver | Prioritas | Diselesaikan di | Status Setelah Iterasi 3 |
|---|---|---|---|
| `UC-01`, `UC-02` | Utama | Iterasi 1 | Terpenuhi secara desain *(uji aktual di Tahap 2)* |
| `UC-03` | Utama | Iterasi 2 | Terpenuhi secara desain *(uji aktual di Tahap 2)* |
| `UC-04` | Utama | Iterasi 3 | Terpenuhi secara desain *(uji aktual di Tahap 2)* |
| `QA-01` (*Maintainability*) | **(H, M)** | Iterasi 1 (`ADR-001`) | Terpenuhi secara desain — *menunggu bukti tes `T28`* |
| `QA-02` (*Security*) | **(H, H)** | Iterasi 2 (`ADR-002`) | Terpenuhi secara desain — *menunggu bukti tes `T28`* |
| `QA-03` (*Reliability*) | **(H, H)** | Iterasi 3 (`ADR-003`) | Terpenuhi secara desain — *menunggu bukti tes `T28`* |
| `CON-01`–`CON-04`, `CRN-01`–`CRN-03` | Wajib / Kritis | Iterasi 1–3 | Terpenuhi secara desain |

**Kesimpulan:** Seluruh 3 skenario QA, 4 Use Case inti, 4 kendala, dan 3 concern telah terjawab dalam 3 iterasi ADD 3.0. Tahap selanjutnya adalah membuktikan `QA-01`, `QA-02`, dan `QA-03` lewat prototipe nyata (`Tahap 2`).
