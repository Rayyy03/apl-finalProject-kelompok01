# Ringkasan Wawancara 05 (`R5`)

- **Tanggal:** 22 Oktober 2026 *(bukti lapangan studi kasus UTS, diadaptasi ke Final Project)*
- **Responden (peran saja, teranonimkan):** Staf unit kerja penerima disposisi laporan (`SH-03`)
- **Pewawancara:** Muhammad Widyadhana Rafi Putra (`13020240108`)
- **Subsistem yang dibahas:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)

## Pertanyaan dan Ringkasan Jawaban

| Pertanyaan | Ringkasan Jawaban |
|---|---|
| Apa kendala yang sering dialami unit kerja ketika menerima limpahan laporan pengaduan untuk ditindaklanjuti? | Terkadang deskripsi lokasi atau bukti kejadian kurang jelas, atau masalah yang dilaporkan sebenarnya merupakan wewenang unit lain maupun membutuhkan koordinasi lintas-unit (misalnya antara Fakultas dan Biro Umum/PDTI). |
| Bagaimana proses pencatatan hasil tindak lanjut (seperti perbaikan layanan, klarifikasi, atau mediasi) dilakukan? | Unit kerja perlu memperbarui status penanganan dan mengunggah tanggapan resmi agar dapat dilihat kembali oleh admin maupun pelapor melalui halaman cek tiket. |
| Apa yang dibutuhkan unit kerja agar koordinasi tindak lanjut dan penyampaian umpan balik berjalan lancar? | Kejelasan status unit penanggung jawab pada tiap tahap, fitur pengalihan/eskalasi laporan antar-unit yang tercatat riwayatnya, serta notifikasi tugas baru yang masuk ke unit. |

## Keterlacakan pada Final Project (ADD 3.0)

- **Driver & Kendala:** `UC-02`, `UC-03`, `UC-04`, `QA-01` (aturan disposisi mudah disesuaikan antar-unit), `QA-03` (notifikasi tugas/perubahan status asinkron via antrean).
- **Iterasi & ADR:** Iterasi 1 ([`ADR-001`](../../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)) dan Iterasi 3 ([`ADR-003`](../../adr/ADR-003-antrean-notifikasi-asinkron.md)).
