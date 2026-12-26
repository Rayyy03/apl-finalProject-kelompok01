# Lampiran C — Pembagian Tugas dan Log Kontribusi Anggota (`T01`–`T30`)

- **Mata Kuliah:** Arsitektur Perangkat Lunak (Final Project — ADD 3.0)
- **Kelas / Kelompok:** C4 / Kelompok 01
- **Layanan Studi Kasus:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)
- **Tanggal Pembaruan:** `26/12/2026` | **Verifikator:** `Muhammad Widyadhana Rafi Putra (13020240108)`

---

## 1. Daftar Anggota Resmi & Kode PIC

| Kode PIC | Nama Lengkap | Stambuk / NIM | Akun GitHub | Peran Utama |
|---|---|---|---|---|
| **A1** | Muhammad Widyadhana Rafi Putra | `13020240108` | [@Kiano-Ksl](https://github.com/Kiano-Ksl) | Konteks & Stakeholder, Iterasi 1, Diagram Konteks/Use Case/Activity/State/Component/Package/Blueprint/Gaya/Strategy, Pemetaan 4+1 & Cloud, Matriks Pelacakan, Finalisasi Laporan |
| **A2** | Abrar Raynaldo Arifuddin | `13020240101` | [@Rayyy03](https://github.com/Rayyy03) | Bukti Wawancara/Observasi, QA & Utility Tree, Iterasi 2–3, Diagram Class/Sequence/Deployment/Pola Arsitektur/Proxy/Repository, Evaluasi ATAM & ADR, Prototipe & Pengujian Aktual `T28` |

---

## 2. Matriks Pembagian Tugas dan Status Pekerjaan (`T01`–`T30`)

Urutan dan judul 30 item di bawah ini disamakan 100% dengan tabel resmi **Lampiran C** `Template Laporan Final Project ADD 3.0.docx`, dengan pembagian merata **15 item untuk `A1`** dan **15 item untuk `A2`**.

| ID | Item / Topik | PIC | Status | Bukti / Keluaran | Alasan / Tindak Lanjut |
|---|---|---|---|---|---|
| `T01` | Konteks dan stakeholder | `A1` | **Selesai** | [`README.md`](../README.md), [`evaluation/komponen-dan-cloud.md`](../evaluation/komponen-dan-cloud.md), BAB I `.docx` | Ruang lingkup In-Scope/Out-of-Scope, tujuan desain, dan matriks Power/Interest `SH-01`–`SH-04` lengkap. |
| `T02` | Bukti observasi / wawancara | `A2` | **Selesai** | [`evidence/wawancara/`](../evidence/wawancara/) (`R1`–`R5`), [`evidence/observasi/`](../evidence/observasi/) (`ss-01`–`ss-04`) | Seluruh data responden anonim dan 4 tangkapan layar formulir bebas PII. |
| `T03` | Kebutuhan fungsional | `A1` | **Selesai** | [`evaluation/matriks-pelacakan.md`](../evaluation/matriks-pelacakan.md), BAB II (Subbab 2.1) | 4 Use Case inti (`UC-01`–`UC-04`) beserta alasan arsitektural terverifikasi. |
| `T04` | Skenario atribut kualitas | `A2` | **Selesai** | [`iterations/iterasi-01.md`](../iterations/iterasi-01.md)–[`03.md`](../iterations/iterasi-03.md), BAB II (Subbab 2.2) | 3 skenario QA 6-bagian ISO/IEC 25010 (`QA-01`, `QA-02`, `QA-03`) terukur lengkap. |
| `T05` | Utility tree dan prioritas | `A2` | **Selesai** | [`diagrams/utility-tree/utility-tree.drawio`](../diagrams/utility-tree/utility-tree.drawio) (+ `.png`) | Pohon kualitas berlegenda dengan bobot bisnis/teknis `(H, M)` dan `(H, H)`. |
| `T06` | Kendala, concern, driver | `A2` | **Selesai** | [`evaluation/matriks-pelacakan.md`](../evaluation/matriks-pelacakan.md), BAB II (Subbab 2.3–2.5) | 4 kendala (`CON-01`–`CON-04`), 3 concern (`CRN-01`–`CRN-03`), dan daftar driver terpilih lengkap. |
| `T07` | Iterasi ADD 1 | `A1` | **Selesai** | [`iterations/iterasi-01.md`](../iterations/iterasi-01.md), [`sketsa-iterasi-01.drawio`](../diagrams/blueprint/sketsa-iterasi-01.drawio) (+ `.png`) | Langkah 2–7 ADD 3.0 lengkap (Modular Monolith, Strategy Pattern, Repository Pattern). |
| `T08` | Iterasi ADD 2 | `A2` | **Selesai** | [`iterations/iterasi-02.md`](../iterations/iterasi-02.md), [`sketsa-iterasi-02.drawio`](../diagrams/blueprint/sketsa-iterasi-02.drawio) (+ `.png`) | Langkah 2–7 ADD 3.0 lengkap (Protection Proxy, `IdentityVaultDB`, `AuditTrailLogger`). |
| `T09` | Iterasi ADD 3 | `A2` | **Selesai** | [`iterations/iterasi-03.md`](../iterations/iterasi-03.md), [`sketsa-iterasi-03.drawio`](../diagrams/blueprint/sketsa-iterasi-03.drawio) (+ `.png`) | Langkah 2–7 ADD 3.0 lengkap (Antrean Notifikasi Asinkron, retry ≤ 3x, DLQ, `/amanah/cek`). |
| `T10` | Diagram konteks | `A1` | **Selesai** | [`diagrams/context/context-diagram.drawio`](../diagrams/context/context-diagram.drawio) (+ `.png`) | Diagram konseptual Non-UML berlegenda memetakan batas subsistem dan entitas luar. |
| `T11` | Use case diagram | `A1` | **Selesai** | [`diagrams/uml/01-use-case.drawio`](../diagrams/uml/01-use-case.drawio) (+ `.png`) | UML 2.5.1 baku: seluruh 4 aktor eksternal pakai *stick figure*, asosiasi polos, `«include»`/`«extend»` tepat. |
| `T12` | Class diagram | `A2` | **Selesai** | [`diagrams/uml/02-class.drawio`](../diagrams/uml/02-class.drawio) (+ `.png`) | UML 2.5.1 3-kompartemen lengkap visibilitas, tipe, kardinalitas, sinkron dengan `prototype/src/`. |
| `T13` | Sequence diagram | `A2` | **Selesai** | [`diagrams/uml/05-sequence.drawio`](../diagrams/uml/05-sequence.drawio) (+ `.png`) | UML 2.5.1 alur kirim Rahasia, `enqueue()` asinkron, dan blok `alt` masking/HTTP 403. |
| `T14` | Activity diagram | `A1` | **Selesai** | [`diagrams/uml/06-activity.drawio`](../diagrams/uml/06-activity.drawio) (+ `.png`) | UML 2.5.1 4 swimlane, Initial/Final, Decision `[guard]`, dan Fork respons/antrean. |
| `T15` | State machine diagram | `A1` | **Selesai** | [`diagrams/uml/07-state-machine.drawio`](../diagrams/uml/07-state-machine.drawio) (+ `.png`) | UML 2.5.1 siklus hidup 1 objek `TiketLaporan (AMANAH-XXXXXX)` berformat `event [guard] / effect`. |
| `T16` | Component diagram | `A1` | **Selesai** | [`diagrams/uml/03-component.drawio`](../diagrams/uml/03-component.drawio) (+ `.png`) | UML 2.5.1 simbol `«component»` lengkap antarmuka *provided* (lollipop) & *required* (socket). |
| `T17` | Package diagram | `A1` | **Selesai** | [`diagrams/uml/04-package.drawio`](../diagrams/uml/04-package.drawio) (+ `.png`) | UML 2.5.1 simbol folder `«package»` sesuai modul kode `prototype/src/` (bukan node server). |
| `T18` | Deployment diagram | `A2` | **Selesai** | [`diagrams/uml/08-deployment.drawio`](../diagrams/uml/08-deployment.drawio) (+ `.png`) | UML 2.5.1 node kubus 3D `«device»`/`«executionEnvironment»`, artefak, dan protokol solid. |
| `T19` | Blueprint arsitektur | `A1` | **Selesai** | [`diagrams/blueprint/blueprint-arsitektur.drawio`](../diagrams/blueprint/blueprint-arsitektur.drawio) (+ `.png`) | Konsolidasi logis 3 iterasi ADD berlegenda Non-UML. |
| `T20` | Gaya arsitektur terpilih | `A1` | **Selesai** | [`diagrams/architectural-style/gaya-modular-monolith.drawio`](../diagrams/architectural-style/gaya-modular-monolith.drawio) (+ `.png`) | Gambar terpisah Layered Modular Monolith dengan arah dependensi *top-down* & anti-bypass. |
| `T21` | Pola arsitektur terpilih | `A2` | **Selesai** | [`diagrams/architectural-style/pola-vault-dan-queue.drawio`](../diagrams/architectural-style/pola-vault-dan-queue.drawio) (+ `.png`) | Gambar terpisah Security Gateway/Identity Vault, Object Storage, dan Async Queue + DLQ. |
| `T22` | Pola desain 1: Strategy Pattern | `A1` | **Selesai** | [`diagrams/design-patterns/01-strategy-pattern.drawio`](../diagrams/design-patterns/01-strategy-pattern.drawio) (+ `.png`) | UML 2.5.1 Class Diagram `DispositionRuleEngine` & 3 kelas strategi rute (`QA-01`). |
| `T23` | Pola desain 2: Protection Proxy Pattern | `A2` | **Selesai** | [`diagrams/design-patterns/02-protection-proxy.drawio`](../diagrams/design-patterns/02-protection-proxy.drawio) (+ `.png`) | UML 2.5.1 Class Diagram `AccessControlGuard`, `ReportDataService`, Vault & Audit (`QA-02`). |
| `T24` | Pola desain 3: Repository Pattern | `A2` | **Selesai** | [`diagrams/design-patterns/03-repository-pattern.drawio`](../diagrams/design-patterns/03-repository-pattern.drawio) (+ `.png`) | UML 2.5.1 Class Diagram murni `IReportRepository`/`ReportCoreDB` & `IEvidenceRepository`/`EvidenceObjectStore`. |
| `T25` | 4+1 view dan pemetaan cloud | `A1` | **Selesai** | [`evaluation/komponen-dan-cloud.md`](../evaluation/komponen-dan-cloud.md), BAB IV (Subbab 4.1.3 & 4.3) | Pemetaan 4+1 Views, kontrak komponen, dan analisis IaaS/PaaS/SaaS hemat biaya PDTI. |
| `T26` | Evaluasi ATAM dan ADR | `A2` | **Selesai** | [`evaluation/atam.md`](../evaluation/atam.md), [`adr/ADR-001`](../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)–[`ADR-003`](../adr/ADR-003-antrean-notifikasi-asinkron.md) | Evaluasi ATAM (sensitivitas, trade-off, risiko, non-risiko, bukti `T28`) & 3 ADR lengkap. |
| `T27` | Matriks pelacakan driver | `A1` | **Selesai** | [`evaluation/matriks-pelacakan.md`](../evaluation/matriks-pelacakan.md), BAB V (Subbab 5.3) | Pelacakan utuh Driver → Iterasi → ADR → 19 Diagram → Evaluasi ATAM & uji `T28`. |
| `T28` | Pengujian aktual skenario QA | `A2` | **Selesai** | [`prototype/`](../prototype/), [`laporan-uji-t28.md`](../evidence/hasil-pengujian/laporan-uji-t28.md), [`ss-05-hasil-uji-t28-windows11.png`](../evidence/hasil-pengujian/ss-05-hasil-uji-t28-windows11.png) | Prototipe FastAPI+SQLite lulus 3/3 QA pada Windows 11 Python 3.14.10 (angka nyata terlampir). |
| `T29` | Repository dan bukti kontribusi | `A2` | **Selesai** | [`README.md`](../README.md), [`contributions/pembagian-tugas.md`](pembagian-tugas.md) | Struktur repo bersih, riwayat commit rapi, seluruh 19 `.drawio`/`.png` dan kode prototipe sinkron. |
| `T30` | Kesimpulan, referensi, finalisasi | `A1` | **Selesai** | [`report/FinalProject_C4_Kelompok01_AMANAH-UMI.docx`](../report/FinalProject_C4_Kelompok01_AMANAH-UMI.docx) | Laporan resmi dari template dosen (BAB I–VI 25–30 hal, 0 placeholder, IEEE `[1]–[6]`, Lampiran A–C). |

---

## 3. Rekap Status & Distribusi Beban Kerja (`T01`–`T30`)

### A. Rekap Status Keseluruhan

| Selesai | Tunda | Gagal | Total Item |
|---:|---:|---:|---:|
| **30** | **0** | **0** | **30** |

### B. Rekap Beban Kerja per PIC (15 / 15)

| Kode PIC | Nama Anggota | Selesai | Tunda | Gagal | Total Item | Persentase |
|---|---|---:|---:|---:|---:|---:|
| **`A1`** | Muhammad Widyadhana Rafi Putra (`13020240108`) | 15 | 0 | 0 | **15** | 50,0% |
| **`A2`** | Abrar Raynaldo Arifuddin (`13020240101`) | 15 | 0 | 0 | **15** | 50,0% |
| **Total** | **Kelompok 01 — Kelas C4** | **30** | **0** | **0** | **30** | **100,0%** |
