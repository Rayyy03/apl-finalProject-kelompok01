# Rencana Prototipe Ringan & Pengujian Aktual QA (`T27` & `T28`)

> **Status Saat Ini (Tahap 1):** Ini adalah rencana desain prototipe. Kode prototipe (`T27`) dan eksekusi 3 tes otomatis (`T28`) baru dikerjakan pada **Tahap 2**. Belum ada angka hasil tes aktual yang dicatat sebelum tes benar-benar dijalankan dan log-nya tersimpan di `evidence/hasil-pengujian/`.

---

## 1. Tujuan Prototipe

Prototipe ringan ini dibuat untuk menguji dan membuktikan secara nyata bahwa rancangan dari `ADR-001`, `ADR-002`, dan `ADR-003` memenuhi **`QA-01`**, **`QA-02`**, dan **`QA-03`**.

---

## 2. Teknologi & Struktur Sederhana (Tahap 2)

Menggunakan **Python 3 + FastAPI + SQLite** agar ringan, tidak butuh server tambahan, dan gampang dijalankan dengan satu perintah:
- `ReportCoreDB` → berkas SQLite khusus data laporan & status tiket (indeks unik `ticket_code`).
- `IdentityVaultDB` → berkas SQLite terpisah khusus data diri pelapor.
- `EvidenceObjectStore` → folder penyimpanan berkas terpisah dengan pengecekan tipe & batas `10 MB`.
- `NotificationQueueBroker` + `NotificationWorker` → antrean latar belakang dengan simulasi gateway Email/WA lambat/gagal dan *retry* `≤ 3x`.

```text
prototype/
├── README.md
├── requirements.txt
├── src/
│   ├── main.py                  # ReportController (4 endpoint simpel) + ReportService
│   ├── disposition.py           # DispositionRuleEngine & IDispositionStrategy (3 strategi)
│   ├── security.py              # AccessControlGuard (Proxy), IdentityVaultDB, AuditTrailLogger
│   ├── storage.py               # ReportCoreDB & EvidenceObjectStore (Repository)
│   └── notification.py          # NotificationQueueBroker, NotificationWorker, Gateway simulasi
└── tests/
    └── run_qa_tests.py          # 3 skenario tes otomatis (QA-01, QA-02, QA-03) -> simpan log
```

---

## 3. Daftar 4 Endpoint Simpel

| No. | Method & URL | Kegunaan |
|---:|---|---|
| 1 | `POST /api/reports` | Kirim laporan (Terbuka/Rahasia/Anonim) + unggah bukti (`≤ 10 MB`), tentukan unit lewat `DispositionRuleEngine`, simpan tiket & masukkan tugas notifikasi ke antrean. |
| 2 | `GET /api/amanah/cek/{ticket_code}` | Cek status tiket secara publik tanpa login SSO (`< 2 detik`). |
| 3 | `GET /api/reports/{ticket_code}` | Buka detail laporan oleh `UnitStaff` atau `Admin` lewat `AccessControlGuard` (otomatis samarkan `[RAHASIA-TERLINDUNGI]` untuk `UnitStaff` + tulis `AuditTrailLogger`). |
| 4 | `GET /api/vault/{identity_ref_id}` | Uji akses langsung ke `IdentityVaultDB` (wajib ditolak `HTTP 403` jika dipanggil `UnitStaff` atau publik + tulis `AuditTrailLogger`). |

---

## 4. Rencana 3 Skenario Pengujian Otomatis (`T28`)

| No. | Tes & Driver | Cara Menguji di Prototipe | Syarat Lulus (*Pass*) |
|---:|---|---|---|
| 1 | **Tes 1 — `QA-01` (*Maintainability* / Strategy)** | Menambah/mengubah aturan rute kategori pada `DispositionRuleEngine` melalui kelas `IDispositionStrategy`, lalu menjalankan tes pemetaan 15 kategori. | `0` baris berubah di `ReportController` (formulir publik), seluruh rute kategori tepat, dan waktu perubahan `≤ 2 jam`. |
| 2 | **Tes 2 — `QA-02` (*Security* / Proxy)** | Mengirim laporan mode `Rahasia`, membukanya sebagai `UnitStaff` via `GET /api/reports/{ticket}`, mencoba akses langsung ke `GET /api/vault/{ref_id}`, lalu mengukur waktu tulis `AuditTrailLogger`. | `100%` identitas tersamar `[RAHASIA-TERLINDUNGI]`, `100%` akses ilegal ke *vault* ditolak `HTTP 403`, dan waktu catat audit log `< 200 ms`. |
| 3 | **Tes 3 — `QA-03` (*Reliability* / Queue & Storage)** | Mengirim **50 laporan + berkas bukti `≤ 10 MB`** bersamaan (plus uji tolak berkas `> 10 MB`) saat gateway notifikasi disimulasikan lambat/gagal, memeriksa log *retry* `NotificationWorker`, lalu mengukur kecepatan `GET /api/amanah/cek/{ticket}` untuk 50 tiket. | `≥ 99,9%` tiket berhasil tercatat (50/50 tersimpan), berkas `> 10 MB` ditolak, notifikasi dicoba ulang tepat `≤ 3x` lalu masuk DLQ, dan waktu respons `/amanah/cek` `< 2 detik`. |

---

## 5. Cara Menjalankan (Aktif pada Tahap 2)

```bash
cd prototype
pip install -r requirements.txt
python3 tests/run_qa_tests.py
```

Hasil log mentah dari perintah di atas akan otomatis disimpan ke `evidence/hasil-pengujian/` sebagai bukti nyata `T28`.
