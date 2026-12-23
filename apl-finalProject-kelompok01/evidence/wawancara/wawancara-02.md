# Ringkasan Wawancara 02 (`R2`)

- **Tanggal:** 21 Oktober 2026 *(bukti lapangan studi kasus UTS, diadaptasi ke Final Project)*
- **Responden (peran saja, teranonimkan):** Mahasiswa semester 5 (`SH-01`)
- **Pewawancara:** Abrar Raynaldo Arifuddin (`13020240101`)
- **Subsistem yang dibahas:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)

## Pertanyaan dan Ringkasan Jawaban

| Pertanyaan | Ringkasan Jawaban |
|---|---|
| Bagaimana pandangan Anda terkait fitur pelaporan kategori sensitif (seperti perundungan, kekerasan seksual, gratifikasi, atau etika) di AMANAH? | Fitur tersebut sangat dibutuhkan mahasiswa, tetapi pelapor masih merasa khawatir identitasnya atau isi bukti laporannya diketahui oleh pihak atau unit yang sedang dilaporkan. |
| Di formulir AMANAH sudah ada pilihan mode Terbuka, Rahasia, dan Anonim. Apakah itu sudah cukup membuat Anda tenang? | Mode Anonim membantu karena tidak wajib mengisi identitas, tetapi untuk mode Rahasia (yang tetap mengisi nama, NIM, dan nomor HP), pelapor butuh jaminan bahwa data diri tersebut tidak ikut terlihat oleh staf unit terlapor. |
| Perlindungan seperti apa yang Anda harapkan dari sistem untuk laporan sensitif dan lampiran buktinya? | Data identitas pelapor harus dipisahkan atau disamarkan (*masking*) saat laporan diteruskan ke unit kerja, dan hanya petugas berwenang yang bisa membuka berkas bukti. |

## Keterlacakan pada Final Project (ADD 3.0)

- **Driver & Kendala:** `UC-01`, `UC-03`, `CON-03` (3 mode privasi), `CRN-02`, `QA-02` (100% *masking* `[RAHASIA-TERLINDUNGI]` untuk Staf Unit, `HTTP 403` akses ilegal ke *vault*, audit log `< 200 ms`).
- **Iterasi & ADR:** Iterasi 2 ([`ADR-002`](../../adr/ADR-002-proteksi-identitas-rahasia-proxy-vault.md)).

## Bukti Tangkapan Layar Terkait

![Tangkapan layar opsi kerahasiaan identitas Terbuka, Rahasia, dan Anonim AMANAH UMI](../observasi/ss-02-opsi-privasi-identitas.png)

**Keterangan:** Tampilan pilihan tingkat kerahasiaan identitas (**Terbuka, Rahasia, dan Anonim**) beserta kolom data diri pelapor dalam kondisi kosong tanpa identitas pribadi.
