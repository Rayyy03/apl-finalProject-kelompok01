# Ringkasan Wawancara 01 (`R1`)

- **Tanggal:** 21 Oktober 2026 *(bukti lapangan studi kasus UTS, diadaptasi ke Final Project)*
- **Responden (peran saja, teranonimkan):** Mahasiswa semester 5 (`SH-01`)
- **Pewawancara:** Muhammad Widyadhana Rafi Putra (`13020240108`)
- **Subsistem yang dibahas:** Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah`)

## Pertanyaan dan Ringkasan Jawaban

| Pertanyaan | Ringkasan Jawaban |
|---|---|
| Apakah Anda mengetahui dan pernah membuka portal pengaduan AMANAH UMI (`umi.ac.id/amanah`)? | Mengetahui portal tersebut sebagai kanal aduan resmi kampus dan melihat bahwa formulirnya langsung terbuka untuk publik tanpa perlu *login* SSO terlebih dahulu. |
| Apa kendala yang Anda rasakan saat mengisi formulir pengiriman laporan di halaman AMANAH? | Cukup bingung membedakan 5 jenis laporan (*Aspirasi, Pengaduan, Saran, Apresiasi, Permohonan Informasi*) serta memilih dari 15 kategori masalah dan unit tujuan yang tepat. |
| Apa harapan Anda setelah berhasil mengirimkan laporan melalui formulir tersebut? | Ingin ada petunjuk singkat pada tiap kategori agar tidak salah pilih unit, serta mendapatkan konfirmasi yang jelas bahwa laporan dan kode tiket benar-benar sudah tercatat di sistem. |

## Keterlacakan pada Final Project (ADD 3.0)

- **Driver & Kendala:** `UC-01`, `UC-02`, `CON-01` (tanpa SSO), `QA-01` (isolasi aturan rute 5 jenis & 15 kategori), `QA-03` (kepastian pencatatan tiket).
- **Iterasi & ADR:** Iterasi 1 ([`ADR-001`](../../adr/ADR-001-isolasi-aturan-disposisi-dan-object-storage.md)) dan Iterasi 3 ([`ADR-003`](../../adr/ADR-003-antrean-notifikasi-asinkron.md)).

## Bukti Tangkapan Layar Terkait

![Tangkapan layar pilihan jenis laporan dan 15 kategori permasalahan AMANAH UMI](../observasi/ss-01-kategori-dan-jenis-laporan.png)

**Keterangan:** Tampilan antarmuka formulir publik AMANAH UMI (`https://umi.ac.id/amanah`) tanpa *login* SSO yang memuat 5 pilihan Jenis Laporan dan 15 pilihan Kategori Permasalahan (ditambah opsi *Lainnya*), dalam kondisi kosong tanpa data pribadi.
