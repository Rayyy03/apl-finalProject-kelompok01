# Ringkasan Wawancara 03 (`R3`)

- **Tanggal:** 22 Oktober 2026 *(bukti lapangan studi kasus UTS, diadaptasi ke Final Project)*
- **Responden (peran saja, teranonimkan):** Mahasiswa semester 3 (`SH-01`)
- **Pewawancara:** Muhammad Widyadhana Rafi Putra (`13020240108`)
- **Subsistem yang dibahas:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)

## Pertanyaan dan Ringkasan Jawaban

| Pertanyaan | Ringkasan Jawaban |
|---|---|
| Apa kendala yang Anda temui terkait pengunggahan bukti pendukung pada formulir AMANAH? | Formulir mendukung banyak format (`PDF, JPG, PNG, DOCX, MP4, MP3`), namun batas ukuran maksimal 10 MB cukup menyulitkan untuk bukti video (MP4), ditambah risiko gagal unggah jika koneksi internet sedang lambat. |
| Bagaimana pengalaman Anda terkait cara melacak tindak lanjut laporan menggunakan kode tiket `AMANAH-XXXXXX` di halaman `/amanah/cek`? | Pelacakan dengan kode tiket mudah digunakan, tetapi sangat berisiko jika pelapor lupa menyimpan kode tiket tersebut setelah menutup halaman web. |
| Bagaimana seharusnya sistem memberi tahu perkembangan tindak lanjut laporan kepada pelapor? | Sistem sebaiknya mengirimkan salinan kode tiket `AMANAH-XXXXXX` dan notifikasi perubahan status secara otomatis ke Email atau WhatsApp (bagi pelapor non-anonim), sehingga tidak perlu mengecek halaman web berulang kali. |

## Keterlacakan pada Final Project (ADD 3.0)

- **Driver & Kendala:** `UC-01`, `UC-04`, `CON-01`, `CON-02` (bukti maks 10 MB di `EvidenceObjectStore`), `CRN-03`, `QA-03` (antrean notifikasi asinkron *retry* ≤ 3x, 99,9% tiket tercatat, `/amanah/cek` `< 2 detik`).
- **Iterasi & ADR:** Iterasi 1 ([`ADR-001`](../../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)) dan Iterasi 3 ([`ADR-003`](../../adr/ADR-003-antrean-notifikasi-asinkron.md)).

## Bukti Tangkapan Layar Terkait

![Tangkapan layar fasilitas unggah bukti pendukung maksimal 10 MB AMANAH UMI](../observasi/ss-03-unggah-bukti-pendukung.png)

**Keterangan:** Tampilan fasilitas unggah berkas bukti pendukung pada formulir AMANAH UMI yang membatasi ukuran lampiran maksimal 10 MB dengan format `PDF, JPG, PNG, DOCX, MP4, MP3`.
