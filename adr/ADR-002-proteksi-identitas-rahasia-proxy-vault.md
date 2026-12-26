# ADR-002: Perlindungan Identitas Mode Rahasia Menggunakan Protection Proxy, Identity Vault, dan Audit Log

| Field | Isi |
|---|---|
| **ID** | `ADR-002` |
| **Judul** | Perlindungan Identitas Mode Rahasia Menggunakan Protection Proxy, Identity Vault, dan Audit Log |
| **Status** | Diterima (*Accepted*) |
| **Tanggal** | 23 Desember 2026 |
| **Pengambil Keputusan** | Kelompok 01 — Kelas C4 (`A1`, `A2`) |
| **Iterasi ADD 3.0** | Iterasi 2 ([`iterations/iterasi-02.md`](../iterations/iterasi-02.md)) |
| **Driver Terkait** | `QA-02`, `UC-01`, `UC-03`, `CON-03`, `CRN-02` |

---

## 1. Konteks

- **Fakta lapangan:** Formulir AMANAH UMI (`evidence/observasi/ss-02-opsi-privasi-identitas.png`) menyediakan 3 mode privasi (`CON-03`): **Terbuka** (identitas boleh dilihat), **Rahasia** (pelapor mengisi Nama, NIM/NIP, HP, Email, tetapi hanya boleh diketahui pengelola), dan **Anonim** (tanpa mengisi identitas).
- **Masalah:** Pada wawancara `R2` (`wawancara-02.md`), mahasiswa khawatir data dirinya pada laporan mode *Rahasia* ikut terbaca oleh Staf Unit yang sedang dilaporkan. Pada wawancara `R4` (`wawancara-04.md`), pengelola membutuhkan catatan riwayat (*audit log*) atas setiap akses laporan sensitif.
- **Target (`QA-02`):** `100%` data identitas pelapor mode *Rahasia* wajib disamarkan menjadi **`[RAHASIA-TERLINDUNGI]`** saat dibuka Staf Unit, akses langsung ke penyimpanan identitas ditolak **`HTTP 403`**, dan pencatatan ke *audit log* selesai dalam **`< 200 ms`**.

---

## 2. Alternatif yang Dipertimbangkan

| Alternatif | Penjelasan Singkat | Kelebihan | Kekurangan | Status |
|---|---|---|---|---|
| **Alternatif 2A: Tabel Tunggal + Sembunyikan di Tampilan Web (UI)** | Data diri dan isi laporan disimpan di 1 tabel; server mengirim semua data lalu tampilan web menyembunyikan nama pelapor. | Sangat mudah dibuat. | Tidak aman: Staf Unit tetap bisa melihat data diri asli lewat respons API di browser (*Inspect Element / Network*). Gagal memenuhi `QA-02`. | Ditolak |
| **Alternatif 2B: Cek Hak Akses Tersebar di Tiap Endpoint** | Data identitas masih di tabel yang sama, lalu pengecekan peran dipasang terpisah di setiap fungsi backend. | Tidak perlu memisah basis data. | Rawan lupa pasang pengecekan saat ada endpoint baru; satu kelalaian saja bisa membocorkan data pelapor. | Ditolak |
| **Alternatif 2C: Pemisahan `IdentityVaultDB` + *Protection Proxy* (`AccessControlGuard`) + `AuditTrailLogger`** | Data diri pelapor disimpan terpisah di `IdentityVaultDB`; semua permintaan baca laporan wajib melewati satu gerbang `AccessControlGuard` (*Protection Proxy*) yang menyamarkan identitas, memblokir akses ilegal (`HTTP 403`), dan mencatat log ke `AuditTrailLogger`. | Pemeriksaan hak akses terpusat di satu pintu; Staf Unit tidak pernah mengakses `IdentityVaultDB`; jejak audit otomatis tercatat. | Menambah satu lapisan pengecekan sehingga sedikit menambah waktu baca laporan (harus dijaga `< 200 ms`). | **Dipilih** |

---

## 3. Keputusan

Kami memutuskan untuk menerapkan **Protection Proxy Pattern** dan pemisahan penyimpanan identitas:
1. **`IdentityVaultDB` (Basis Data Identitas Terpisah):** Menyimpan data diri pelapor (*Nama, NIM/NIP, HP, Email*) secara terpisah dari tabel isi laporan (`ReportCoreDB`) dan dihubungkan hanya lewat kode acak `identity_ref_id`. Khusus mode **Anonim**, tidak ada data yang ditulis ke `IdentityVaultDB`.
2. **`AccessControlGuard` (Protection Proxy):** Mengimplementasikan antarmuka **`IReportAccessService`** di depan **`ReportDataService`** sebagai satu-satunya pintu baca data laporan:
   - Jika peminta adalah **`UnitStaff`** dan mode laporan adalah **`Rahasia`**, `AccessControlGuard` langsung mengganti seluruh kolom identitas menjadi **`[RAHASIA-TERLINDUNGI]`** tanpa mengambil data dari `IdentityVaultDB`.
   - Jika **`UnitStaff`** atau pengguna publik mencoba memanggil endpoint *vault* secara langsung, `AccessControlGuard` langsung menolak dengan **`HTTP 403 Forbidden`**.
   - Hanya **`Admin`** (pengelola AMANAH) yang diizinkan mengambil data identitas dari `IdentityVaultDB` melalui `AccessControlGuard`.
3. **`AuditTrailLogger`:** Mencatat setiap akses laporan mode *Rahasia* maupun penolakan `HTTP 403` secara berurutan (*append-only*, tidak bisa diubah/dihapus dari aplikasi) meliputi waktu, peran aktor, kode tiket, keputusan (`ALLOW`/`MASKED`/`DENY_403`), dan durasi catat (`latency_ms`).

---

## 4. Rasional

- **Memenuhi `QA-02` & `CRN-02`:** Memisahkan `IdentityVaultDB` membuat Staf Unit secara fisik dan logis terpisah dari data identitas. Menaruh `AccessControlGuard` sebagai *Protection Proxy* menjamin aturan *masking* dan blokir `HTTP 403` berlaku seragam di satu tempat.
- **Kecepatan log `< 200 ms`:** Tabel *audit log* dibuat sederhana (hanya tambah baris baru tanpa *join* berat) agar tidak memperlambat sistem.

---

## 5. Konsekuensi

- **Positif:** Identitas pelapor mode *Rahasia* aman `100%` dari staf unit terlapor; seluruh aktivitas akses dapat diaudit.
- **Negatif / *Trade-off*:** Tambahan pemeriksaan peran dan penulisan *audit log* sedikit menambah waktu respons baca laporan (kompromi antara *Security* dan *Performance*).
- **Mitigasi:** Untuk peran `UnitStaff`, penyamaran `[RAHASIA-TERLINDUNGI]` dilakukan langsung tanpa membuka `IdentityVaultDB` agar tetap cepat.

---

## 6. Kepatuhan dan Verifikasi

Keputusan ini telah dibuktikan secara empiris pada **Tahap 2 (`T28`)** melalui skenario tes otomatis `QA-02` pada Windows 11: `100%` penyamaran `[RAHASIA-TERLINDUNGI]` bagi `UnitStaff` (`10/10`), `100%` penolakan `HTTP 403` akses langsung vault (`10/10`), dan latensi `AuditTrailLogger` rata-rata `11,575 ms` / p95 `19,395 ms` / maks `35,468 ms` (`< 200 ms`, [`evidence/hasil-pengujian/laporan-uji-t28.md`](../evidence/hasil-pengujian/laporan-uji-t28.md)).

---

## 7. Rujukan

[1] L. Bass, P. Clements, and R. Kazman, *Software Architecture in Practice*, 4th ed. Boston, MA, USA: Addison-Wesley, 2021.  
[2] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*. Reading, MA, USA: Addison-Wesley, 1994.  
[3] ISO/IEC, *Systems and Software Quality Requirements and Evaluation (SQuaRE)*, ISO/IEC 25010:2011, 2011.  
[4] OWASP Foundation, "OWASP API Security Top 10 – 2023," 2023. [Online]. Available: https://owasp.org/API-Security/  
[5] Kelompok 01 C4, "Ringkasan Wawancara R2, R4 dan Observasi Mode Privasi AMANAH UMI," `evidence/`, 2026.
