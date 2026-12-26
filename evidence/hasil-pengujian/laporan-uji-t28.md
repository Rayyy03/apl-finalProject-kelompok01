# Laporan Hasil Pengujian Aktual Skenario QA (`T28`)

- **Waktu Eksekusi (UTC):** `2026-12-25T16:38:10.389848+00:00`
- **Lingkungan Uji Aktual:** `Windows 11` | Python `3.14.10` (PowerShell lokal anggota kelompok)
- **Arsitektur Prototipe:** `Modular Monolith (FastAPI + Isolated SQLite + Local Object Store + Async Worker)`
- **Status Keseluruhan:** **LULUS (3/3 Skenario QA Terpenuhi)**

---

## 1. Ringkasan Perbandingan Target vs Hasil Pengukuran Aktual (Windows 11)

| ID QA | Metrik Uji | Target Skenario | Hasil Aktual Prototipe (Windows 11) | Status |
|---|---|---|---|---|
| **`QA-01`** (*Maintainability*) | Perubahan aturan rute kategori (`DispositionRuleEngine`) tanpa ubah UI/Controller publik | `<= 2 jam`, `0` baris berubah di Controller, `0` *downtime* | +`7` baris kelas strategi (`Biro Akademik & Fakultas` -> `Lembaga Dakwah & Pesantren Kampus (LDPK)`), **`0` baris** berubah di `main.py`, `0s` *downtime* (`16/16` kategori valid) | **LULUS** |
| **`QA-02`** (*Security*) | Masking identitas mode `Rahasia` bagi `UnitStaff` | `100%` `[RAHASIA-TERLINDUNGI]` (`0` bocor) | **`100.0%`** (`10/10` tersamar, `0` kebocoran PII, `0` kolom PII di `ReportCoreDB`) | **LULUS** |
| **`QA-02`** (*Security*) | Penolakan akses langsung ke `IdentityVaultDB` | `100%` ditolak `HTTP 403` | **`100.0%`** (`10/10` ditolak `HTTP 403 Forbidden`) | **LULUS** |
| **`QA-02`** (*Security*) | Waktu pencatatan `AuditTrailLogger` (*append-only*) | `< 200 ms` | Rata-rata **`11.575 ms`**, p95 **`19.395 ms`**, maks **`35.468 ms`** | **LULUS** |
| **`QA-03`** (*Reliability*) | Pencatatan 50 kiriman bersamaan + bukti saat gateway lambat/gagal | `>= 99,9%` tiket tercatat | **`100.0%`** (`50/50` tiket tercatat; latensi kirim p95 **`220.819 ms`**) | **LULUS** |
| **`QA-03`** (*Reliability*) | Retry otomatis `NotificationWorker` & *Dead-Letter Queue* + validasi bukti `<= 10 MB` | Retry `<= 3x` -> DLQ; tolak `> 10 MB` | `40` terkirim, `10` gagal permanen masuk DLQ tepat setelah **`3x`** percobaan; berkas `10 MB`=`HTTP 201`, `>10 MB`=`HTTP 413`, `.exe`=`HTTP 400` (`0` BLOB di DB) | **LULUS** |
| **`QA-03`** (*Performance*) | Waktu respons cek tiket publik `/api/amanah/cek/{ticket_code}` | `< 2.000 ms` (`< 2 detik`) | Rata-rata **`4.228 ms`**, p95 **`15.257 ms`**, maks **`29.538 ms`** (`50` permintaan) | **LULUS** |

---

## 2. Bukti Tangkapan Layar Terminal (Windows 11)

![Bukti eksekusi pengujian T28 pada PowerShell Windows 11](ss-05-hasil-uji-t28-windows11.png)

Data metrik terstruktur tersimpan pada [`hasil-uji-t28.json`](hasil-uji-t28.json).
