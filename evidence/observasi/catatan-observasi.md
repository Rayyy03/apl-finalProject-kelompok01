# Catatan Observasi Antarmuka Publik AMANAH UMI

- **Objek Observasi:** Portal Layanan Pengaduan dan Pelaporan AMANAH UMI (`https://umi.ac.id/amanah` dan `https://umi.ac.id/amanah/cek`)
- **Sumber:** Pengamatan langsung antarmuka publik tanpa data pribadi (diadaptasi dan diverifikasi ulang dari artefak studi kasus Kelompok 01 pada Tugas 1 / UTS).

---

## Ringkasan Fakta Observasi untuk Subsistem Fokus (*In-Scope*)

| Kode Bukti | Berkas Tangkapan Layar | Fakta yang Teramati | Keterkaitan Driver & ADR |
|---|---|---|---|
| **OBS-01** | [`ss-01-kategori-dan-jenis-laporan.png`](ss-01-kategori-dan-jenis-laporan.png) | Formulir publik (tanpa *login* SSO) menyediakan **5 Jenis Laporan** (*Aspirasi, Pengaduan, Saran, Apresiasi, Permohonan Informasi*), **15 Kategori Permasalahan** (*Akademik, Kemahasiswaan, SDM, Keuangan, Sarana Prasarana, Pelayanan, Penelitian, Pengabdian, Dakwah, Etika, Gratifikasi, Korupsi, Kekerasan Seksual, Perundungan, Diskriminasi*, plus opsi *Lainnya*), 3 Tingkat Urgensi (*Rendah, Sedang, Tinggi*), Objek Unit/Fakultas, dan Uraian Kronologi. | `UC-01`, `UC-02`, `QA-01`, `CON-01`, `ADR-001` |
| **OBS-02** | [`ss-02-opsi-privasi-identitas.png`](ss-02-opsi-privasi-identitas.png) | Tersedia 3 pilihan **Kerahasiaan Identitas**: **Terbuka** (*identitas boleh diketahui pihak terlapor*), **Rahasia** (*identitas hanya diketahui pengelola*), dan **Anonim** (*tanpa identitas; kolom identitas tidak wajib*). Kolom Identitas Pelapor mencakup Nama Lengkap, Status Pelapor, NIM/NIDN/NIP, Fakultas/Unit Kerja, Program Studi, No. HP/WhatsApp, dan Email (seluruh kolom kosong saat tangkapan layar diambil). | `UC-01`, `UC-03`, `QA-02`, `CON-03`, `ADR-002` |
| **OBS-03** | [`ss-03-unggah-bukti-pendukung.png`](ss-03-unggah-bukti-pendukung.png) | Bagian *Bukti Pendukung* mengizinkan unggahan berkas dengan keterangan: `PDF, JPG, PNG, DOCX, MP4, MP3. Maksimal 10 MB.` | `UC-01`, `QA-03`, `CON-02`, `ADR-001` |
| **OBS-04** | [`ss-04-halaman-lacak-tiket.png`](ss-04-halaman-lacak-tiket.png) | Halaman pelacakan mandiri `/amanah/cek` meminta pengguna memasukkan kode tiket berformat `AMANAH-XXXXXX` tanpa *login* SSO untuk melihat status tindak lanjut. | `UC-04`, `QA-03`, `CON-01`, `ADR-003` |

---

## Verifikasi Kepatuhan Anonimisasi

Keempat tangkapan layar di atas telah diperiksa secara visual pada 23 Desember 2026:
- Tidak memuat nama, NIM/NIP, nomor telepon, email, maupun isi pengaduan siapa pun (seluruh kolom isian formulir dalam kondisi kosong).
- Hanya menampilkan struktur formulir resmi publik AMANAH UMI sebagai dasar fakta kebutuhan arsitektur.
