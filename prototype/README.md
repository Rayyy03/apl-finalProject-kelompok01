# Prototipe Verifikasi Skenario QA AMANAH UMI (`T28`)

Prototipe ringan berbasis **Python 3 + FastAPI + SQLite lokal** (tanpa Docker, Redis, atau basis data server eksternal) untuk menguji dan membuktikan secara nyata skenario kualitas **`QA-01`**, **`QA-02`**, dan **`QA-03`** pada subsistem fokus AMANAH UMI.

---

## 1. Pemetaan Pola Desain & Pola Arsitektur di Kode

| Kategori | Nama Pola | Berkas Kode | Kelas Utama |
|---|---|---|---|
| **Pola Desain 1** | **Strategy Pattern** | [`src/disposition.py`](src/disposition.py) | `DispositionRuleEngine`, `IDispositionStrategy`, `SensitiveRoutingStrategy`, `AcademicRoutingStrategy`, `GeneralRoutingStrategy` |
| **Pola Desain 2** | **Protection Proxy Pattern** | [`src/security.py`](src/security.py) | `IReportAccessService`, `AccessControlGuard` (*Proxy*), `ReportDataService` (*RealSubject*), `IdentityVaultDB`, `AuditTrailLogger` |
| **Pola Desain 3** | **Repository Pattern** *(murni)* | [`src/storage.py`](src/storage.py) | `IReportRepository` → `ReportCoreDB`, `IEvidenceRepository` → `EvidenceObjectStore` |
| **Pola Arsitektur** | **Antrean Pesan Asinkron (*Async Message Queue*)** | [`src/notification.py`](src/notification.py) | `NotificationQueueBroker`, `NotificationWorker` (*retry* `≤ 3x` + DLQ), `ExternalNotificationGateway` |

---

## 2. Struktur Folder `prototype/`

```text
prototype/
├── README.md                # Panduan arsitektur & cara menjalankan di Windows/Linux
├── requirements.txt         # Dependensi ringan (fastapi, uvicorn, pydantic)
├── run_tests.py             # Skrip uji otomatis T28 (QA-01, QA-02, QA-03) -> simpan log
└── src/
    ├── __init__.py
    ├── main.py              # ReportController (4 endpoint inti) & ReportService
    ├── disposition.py       # Pola Desain 1: Strategy Pattern
    ├── security.py          # Pola Desain 2: Protection Proxy + Vault + Audit Log
    ├── storage.py           # Pola Desain 3: Repository Pattern (DB Inti & Bukti <= 10 MB)
    └── notification.py      # Pola Arsitektur: Antrean Notifikasi Asinkron (retry <= 3x)
```

---

## 3. Daftar 4 Endpoint Inti (`src/main.py`)

| No. | Method & URL | Header Opsional | Fungsi |
|---:|---|---|---|
| 1 | `POST /api/reports` | — | Kirim laporan (`Terbuka`/`Rahasia`/`Anonim`) + bukti (`≤ 10 MB`), tentukan unit lewat `DispositionRuleEngine`, simpan tiket, dan masukkan tugas notifikasi ke antrean. |
| 2 | `GET /api/amanah/cek/{ticket_code}` | — | Cek status tiket publik tanpa login SSO (`< 2 detik`). |
| 3 | `GET /api/reports/{ticket_code}` | `X-Actor-Role` (`UnitStaff` / `Admin`) | Buka detail laporan lewat `AccessControlGuard` (otomatis samarkan `[RAHASIA-TERLINDUNGI]` untuk `UnitStaff` + tulis `AuditTrailLogger`). |
| 4 | `GET /api/vault/{identity_ref_id}` | `X-Actor-Role` (`UnitStaff` / `Admin`) | Uji akses langsung ke `IdentityVaultDB` (wajib ditolak `HTTP 403` selain `Admin` + tulis `AuditTrailLogger`). |

---

## 4. Cara Menjalankan di Laptop Windows (3 Perintah)

Buka **PowerShell** atau **Command Prompt (CMD)** di folder utama repo, lalu jalankan:

```powershell
cd prototype
pip install -r requirements.txt
python run_tests.py
```

*(Opsional jika ingin membuka tampilan Swagger API interaktif di browser `http://127.0.0.1:8000/docs`):*
```powershell
python -m uvicorn src.main:app --reload --port 8000
```

Saat `python run_tests.py` selesai dijalankan, laporan dan data log mentah otomatis diperbarui di:
- [`../evidence/hasil-pengujian/laporan-uji-t28.md`](../evidence/hasil-pengujian/laporan-uji-t28.md)
- [`../evidence/hasil-pengujian/hasil-uji-t28.json`](../evidence/hasil-pengujian/hasil-uji-t28.json)
