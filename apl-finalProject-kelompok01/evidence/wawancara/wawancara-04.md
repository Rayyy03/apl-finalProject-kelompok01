# Ringkasan Wawancara 04 (`R4`)

- **Tanggal:** 22 Oktober 2026 *(bukti lapangan studi kasus UTS, diadaptasi ke Final Project)*
- **Responden (peran saja, teranonimkan):** Staf admin pengelola layanan pengaduan (`SH-02`)
- **Pewawancara:** Muhammad Widyadhana Rafi Putra (`13020240108`)
- **Subsistem yang dibahas:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)

## Pertanyaan dan Ringkasan Jawaban

| Pertanyaan | Ringkasan Jawaban |
|---|---|
| Bagaimana proses awal saat laporan dari sivitas akademika masuk ke dalam sistem pengaduan? | Admin harus memeriksa kelengkapan kronologi dan bukti pendukung, lalu memverifikasi apakah kategori permasalahan dan tingkat urgensi (*Rendah, Sedang, Tinggi*) yang dipilih pelapor sudah sesuai. |
| Apa kendala utama dalam proses penugasan (*disposisi*) laporan ke unit kerja atau fakultas terkait? | Pelapor sering salah memilih kategori atau unit objek laporan, sehingga admin harus mengalihkan penugasan secara manual; selain itu sulit memantau unit mana yang belum merespons laporan berurgensi Tinggi. |
| Fitur apa yang paling dibutuhkan pengelola agar laporan tidak menumpuk dan akuntabel? | Pencatatan riwayat perubahan status dan disposisi secara terpusat (*audit trail*), serta aturan alur penugasan yang mudah disesuaikan jika ada perubahan struktur unit kerja di kampus. |

## Keterlacakan pada Final Project (ADD 3.0)

- **Driver & Kendala:** `UC-02`, `UC-03`, `UC-04`, `QA-01` (ubah aturan disposisi `≤ 2 jam`), `QA-02` (*audit log* `< 200 ms`), `CON-04`, `CRN-01`.
- **Iterasi & ADR:** Iterasi 1 ([`ADR-001`](../../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)) dan Iterasi 2 ([`ADR-002`](../../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md)).

## Bukti Tangkapan Layar Terkait

![Tangkapan layar halaman pelacakan status laporan dengan kode tiket AMANAH-XXXXXX](../observasi/ss-04-halaman-lacak-tiket.png)

**Keterangan:** Tampilan halaman pelacakan status laporan (`https://umi.ac.id/amanah/cek`) menggunakan kode tiket berformat `AMANAH-XXXXXX` tanpa data pribadi.
