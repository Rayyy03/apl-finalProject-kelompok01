# Evaluasi Arsitektur — ATAM (*Architecture Tradeoff Analysis Method*)

- **Metode:** **ATAM** (dipilih untuk mengevaluasi kecocokan keputusan arsitektur terhadap 3 skenario kualitas utama `QA-01`, `QA-02`, dan `QA-03`, serta memetakan *Sensitivity Point*, *Trade-off Point*, dan *Risk*).
- **Status Saat Ini (Tahap 1):** Evaluasi berbasis rancangan telah selesai. Kolom **Hasil Uji Aktual (`T28`)** baru akan diisi setelah prototipe dijalankan pada **Tahap 2**.

---

## 1. Ringkasan 3 Pendekatan Arsitektur yang Dievaluasi

1. **Modular Monolith + Strategy Pattern + Penyimpanan Berkas Terpisah (`ADR-001`):** Memisahkan aturan rute 15 kategori di `DispositionRuleEngine` (`IDispositionStrategy`) dan memisahkan berkas bukti `≤ 10 MB` ke `EvidenceObjectStore` (`IEvidenceRepository`).
2. **Protection Proxy + Identity Vault + Audit Log (`ADR-002`):** Memisahkan data diri pelapor ke `IdentityVaultDB`, memaksa seluruh akses melewati `AccessControlGuard` (penyamaran `[RAHASIA-TERLINDUNGI]` + tolak `HTTP 403`), dan mencatat log di `AuditTrailLogger`.
3. **Antrean Pesan Asinkron + Indeks Tiket (`ADR-003`):** Memproses pengiriman notifikasi Email/WA di latar belakang lewat `NotificationQueueBroker` & `NotificationWorker` (*retry* `≤ 3x` + DLQ) dan memasang indeks unik `ticket_code` untuk `/amanah/cek`.

---

## 2. Evaluasi Skenario Kualitas (`QA-01` s.d. `QA-03`)

| ID QA | Target Kualitas (ISO/IEC 25010) | Prioritas | Pendekatan Arsitektur | Titik Sensitif & Trade-off | Status Bukti Aktual (`T28`) |
|---|---|---|---|---|---|
| **`QA-01`** (*Maintainability*) | Ubah aturan 15 kategori di `DispositionRuleEngine` `≤ 2 jam` tanpa ubah tampilan formulir publik | **(H, M)** | Modular Monolith + Strategy Pattern (`ADR-001`) | `SP-01`, `TP-03` | *Menunggu Tahap 2* |
| **`QA-02`** (*Security*) | Mode Rahasia `100%` `[RAHASIA-TERLINDUNGI]` bagi Staf Unit, akses langsung *vault* ditolak `HTTP 403`, audit log `< 200 ms` | **(H, H)** | Protection Proxy + `IdentityVaultDB` + `AuditTrailLogger` (`ADR-002`) | `SP-02`, `TP-01` | *Menunggu Tahap 2* |
| **`QA-03`** (*Reliability*) | `50` kiriman laporan + bukti `≤ 10 MB` bersamaan tercatat `≥ 99,9%` meski gateway lambat, *retry* `≤ 3x`, cek tiket `< 2 detik` | **(H, H)** | Antrean Pesan Asinkron + `EvidenceObjectStore` + Indeks Tiket (`ADR-001`, `ADR-003`) | `SP-03`, `TP-02`, `TP-03` | *Menunggu Tahap 2* |

---

## 3. Titik Sensitivitas (*Sensitivity Points*)

*Titik sensitivitas adalah bagian kecil dari desain yang jika diubah sedikit saja bisa langsung memengaruhi tercapai atau tidaknya target kualitas.*

| ID | Bagian Desain yang Sensitif | Kualitas Terdampak | Penjelasan Sederhana |
|---|---|---|---|
| **`SP-01`** | Pemisahan aturan kategori di `DispositionRuleEngine` (`IDispositionStrategy`) | `QA-01` (*Maintainability*) | Jika aturan rute kembali ditulis langsung di `ReportController`, waktu ubah aturan akan lewat dari 2 jam dan berisiko merusak formulir publik. |
| **`SP-02`** | Posisi tunggal `AccessControlGuard` dan struktur tabel `AuditTrailLogger` | `QA-02` (*Security*) | Jika ada satu jalur baca yang melewati `AccessControlGuard`, data diri pelapor bisa bocor. Jika tabel log terlalu rumit, waktu catat bisa melebihi `200 ms`. |
| **`SP-03`** | Batas *retry* (`≤ 3x`) pada `NotificationWorker` dan indeks `ticket_code` | `QA-03` (*Reliability*) | Jika *retry* tidak dibatasi, antrean bisa menumpuk saat gateway mati. Tanpa indeks `ticket_code` dan pemisahan file 10 MB, `/amanah/cek` bisa melambat melebihi `2 detik`. |

---

## 4. Titik Kompromi (*Trade-off Points*)

*Titik trade-off adalah keputusan yang menaikkan satu kualitas, tetapi sedikit mengorbankan kualitas lainnya.*

| ID | Keputusan | Kualitas yang Naik | Kualitas yang Dikorbankan | Cara Mengatasi (Mitigasi) |
|---|---|---|---|---|
| **`TP-01`** | Cek hak akses lewat `AccessControlGuard` + pisah `IdentityVaultDB` + tulis `AuditTrailLogger` (`ADR-002`) | **Keamanan (`QA-02`)** | **Kecepatan baca laporan internal** (sedikit bertambah karena ada pengecekan & catat log) | Untuk Staf Unit, sistem langsung menyamarkan teks `[RAHASIA-TERLINDUNGI]` tanpa membuka `IdentityVaultDB`, dan tabel log dibuat sangat ringan (`< 200 ms`). |
| **`TP-02`** | Kirim notifikasi secara asinkron lewat antrean (`ADR-003`) | **Keandalan simpan tiket (`QA-03`: 99,9%)** | **Kecepatan masuknya email/WA** (ada jeda beberapa detik) | Kode tiket `AMANAH-XXXXXX` tetap langsung tampil di layar konfirmasi setelah pelapor klik kirim. |
| **`TP-03`** | Pisahkan berkas bukti maks 10 MB ke `EvidenceObjectStore` (`ADR-001`) | **Kecepatan & kemudahan rawat basis data (`QA-01`, `QA-03`)** | **Penyimpanan tidak lagi 1 langkah tunggal** (simpan file dan simpan data tiket terpisah) | Jika simpan data tiket ke `ReportCoreDB` gagal, file yang terlanjur tersimpan langsung dihapus otomatis. |

---

## 5. Risiko Arsitektur (*Risks*) dan Tindak Lanjut

| ID | Risiko | Dampak | Rencana Tindak Lanjut |
|---|---|---|---|
| **`RSK-01`** | Data diri tidak sengaja terbawa di dalam isi/metadata berkas bukti (misalnya nama penulis di file DOCX/PDF atau lokasi foto JPG) pada laporan mode *Rahasia/Anonim*. | Tinggi (*Security*) | Dicatat sebagai risiko tersisa & rekomendasi pengembangan lanjutan (pembersihan metadata file otomatis) pada BAB VI. |
| **`RSK-02`** | Pesan gagal menumpuk di *Dead-Letter Queue* (DLQ) jika server Email/WA kampus mati berhari-hari. | Sedang (*Reliability*) | Menyediakan pengecekan daftar pesan gagal untuk admin/PDTI agar bisa dikirim ulang setelah gateway normal. |
| **`RSK-03`** | Pengembang baru tidak sengaja memanggil `IdentityVaultDB` langsung tanpa lewat `AccessControlGuard`. | Tinggi (*Security*) | Dicegah dengan aturan *code review* dan tes otomatis penolakan `HTTP 403` pada `T28`. |
