# ADR-001: Pemisahan Aturan Disposisi Kategori (Strategy Pattern) dan Penyimpanan Berkas Bukti Terpisah (Repository Pattern)

| Field | Isi |
|---|---|
| **ID** | `ADR-001` |
| **Judul** | Pemisahan Aturan Disposisi Kategori dan Penyimpanan Berkas Bukti Terpisah |
| **Status** | Diterima (*Accepted*) |
| **Tanggal** | 23 Desember 2026 |
| **Pengambil Keputusan** | Kelompok 01 — Kelas C4 (`A1`, `A2`) |
| **Iterasi ADD 3.0** | Iterasi 1 ([`iterations/iterasi-01.md`](../iterations/iterasi-01.md)) |
| **Driver Terkait** | `QA-01`, `UC-01`, `UC-02`, `CON-02`, `CON-04`, `CRN-01` |

---

## 1. Konteks

- **Fakta lapangan:** Formulir AMANAH UMI (`evidence/observasi/ss-01-kategori-dan-jenis-laporan.png`, `ss-03-unggah-bukti-pendukung.png`) memiliki **5 jenis laporan** (*Aspirasi, Pengaduan, Saran, Apresiasi, Permohonan Informasi*), **15 kategori permasalahan** (*Akademik, Kemahasiswaan, SDM, Keuangan, Sarana Prasarana, Pelayanan, Penelitian, Pengabdian, Dakwah, Etika, Gratifikasi, Korupsi, Kekerasan Seksual, Perundungan, Diskriminasi*, plus *Lainnya*), dan unggahan bukti (`PDF, JPG, PNG, DOCX, MP4, MP3`) maksimal **10 MB** (`CON-02`).
- **Masalah:** Berdasarkan wawancara `R1`, `R4`, dan `R5`, pelapor sering salah memilih tujuan unit dan struktur unit kampus bisa berubah sewaktu-waktu. Sementara itu, tim TI kampus (PDTI UMI) terbatas (`CON-04`). Jika aturan pemetaan unit dicampur langsung ke kode halaman formulir publik, perubahan satu aturan saja berisiko merusak formulir utama. Selain itu, jika berkas bukti sampai 10 MB disimpan langsung di tabel basis data utama, ukuran basis data cepat membengkak.
- **Target (`QA-01`):** Tim pengembang dapat mengubah aturan pemetaan 15 kategori di `DispositionRuleEngine` dalam **`≤ 2 jam`** tanpa mengubah tampilan formulir publik dan tanpa mematikan layanan.

---

## 2. Alternatif yang Dipertimbangkan

### A. Gaya Arsitektur & Aturan Pemetaan Kategori (`QA-01`)

| Alternatif | Penjelasan Singkat | Kelebihan | Kekurangan | Status |
|---|---|---|---|---|
| **Alternatif 1A: Percabangan `if-else` di Controller** | Aturan 15 kategori ditulis langsung di dalam kode penerima formulir publik (`ReportController`). | Cepat dibuat di awal. | Sulit dirawat; setiap perubahan unit kerja memaksa edit kode publik dan rawan merusak fitur lain (`QA-01` tidak tercapai). | Ditolak |
| **Alternatif 1B: *Microservices* Penuh** | Setiap fitur (formulir, disposisi, privasi, berkas) dibuat sebagai aplikasi dan server terpisah. | Pemisahan sangat tinggi. | Terlalu rumit dan boros server untuk 1 subsistem; tidak cocok untuk tim PDTI yang terbatas (`CON-04`). | Ditolak |
| **Alternatif 1C: Modular Monolith + *Strategy Pattern*** | Satu aplikasi yang dibagi rapi menjadi 3 modul terpisah; aturan rute dipisahkan ke `DispositionRuleEngine` memakai antarmuka `IDispositionStrategy`. | Cukup ubah/tambah 1 kelas strategi rute (`≤ 2 jam`) tanpa menyentuh formulir publik; tetap ringan dikelola PDTI (`CON-04`). | Butuh disiplin agar modul tidak saling mencampur kode. | **Dipilih** |

### B. Penyimpanan Berkas Bukti Maksimal 10 MB (`CON-02`)

| Alternatif | Penjelasan Singkat | Kelebihan | Kekurangan | Status |
|---|---|---|---|---|
| **Alternatif 2A: Simpan Biner (BLOB) di Basis Data Utama** | File PDF/foto/video 10 MB disimpan langsung ke dalam tabel `reports`. | Satu transaksi simpan saja. | Basis data cepat penuh, kueri cek tiket melambat, dan *backup* menjadi sangat lambat. | Ditolak |
| **Alternatif 2B: Penyimpanan Berkas Terpisah (*Object Storage*) via *Repository Pattern*** | File fisik disimpan di `EvidenceObjectStore` melalui antarmuka `IEvidenceRepository`; basis data utama (`ReportCoreDB`) hanya menyimpan info ringkas file (nama objek, ukuran, tipe). | Basis data utama tetap kecil dan cepat; lokasi simpan mudah diganti (folder lokal saat prototipe → Object Storage saat produksi). | Jika simpan data laporan gagal setelah file terunggah, file tersebut perlu dihapus otomatis agar tidak menjadi sampah. | **Dipilih** |

---

## 3. Keputusan

Kami memutuskan untuk:
1. Menggunakan gaya arsitektur **Modular Monolith Berlapis** agar 3 modul inti tetap rapi dalam satu aplikasi yang ringan dikelola tim PDTI.
2. Menerapkan **Strategy Pattern** pada **`DispositionRuleEngine`** dengan antarmuka **`IDispositionStrategy`** dan 3 kelas strategi sederhana:
   - `SensitiveRoutingStrategy` (Etika, Gratifikasi, Korupsi, Kekerasan Seksual, Perundungan, Diskriminasi → Satgas PPKS / Komite Etik).
   - `AcademicRoutingStrategy` (Akademik, Kemahasiswaan, Penelitian, Pengabdian, Dakwah → Fakultas / Biro Akademik).
   - `GeneralRoutingStrategy` (Sarana Prasarana, Keuangan, SDM, Pelayanan, Lainnya → Biro Umum / Unit Terkait / Admin AMANAH).
3. Menerapkan **Repository Pattern** melalui **`IEvidenceRepository`** (`EvidenceObjectStore`) untuk memvalidasi tipe berkas (`PDF, JPG, PNG, DOCX, MP4, MP3`) dan ukuran maks `10 MB`, lalu menyimpan file di luar `ReportCoreDB`.

---

## 4. Rasional

- **Memenuhi `QA-01`:** Ketika aturan kategori atau unit tujuan berubah, pengembang cukup mengedit atau menambah strategi pada `DispositionRuleEngine` tanpa menyentuh `ReportController` maupun tampilan publik, sehingga waktu pengerjaan tetap `≤ 2 jam`.
- **Memenuhi `CON-02` & `CON-04`:** Modular Monolith + penyimpanan berkas terpisah menjaga sistem tetap ringan, hemat biaya, dan bebas beban file besar di basis data utama.

---

## 5. Konsekuensi

- **Positif:** Perubahan rute cepat dan aman; ukuran `ReportCoreDB` tetap ringan; mudah diuji per modul.
- **Negatif / *Trade-off*:** Jumlah kelas sedikit bertambah karena pemisahan antarmuka (`IDispositionStrategy`, `IEvidenceRepository`), serta butuh mekanisme hapus berkas otomatis jika penyimpanan metadata ke `ReportCoreDB` gagal.
- **Mitigasi:** Menambahkan pembersihan berkas otomatis (*rollback delete*) pada blok penanganan error saat simpan tiket gagal.

---

## 6. Kepatuhan dan Verifikasi

Keputusan ini telah dibuktikan secara empiris pada **Tahap 2 (`T28`)** melalui skenario tes otomatis `QA-01` (+`7` baris kelas strategi baru, `0` baris berubah di `main.py`, `0s` *downtime*) serta pengujian validasi berkas bukti (`10 MB`=`HTTP 201`, `> 10 MB`=`HTTP 413`, `.exe`=`HTTP 400`, `0` kolom BLOB di `ReportCoreDB`) pada Windows 11 (`evidence/hasil-pengujian/laporan-uji-t28.md`).

---

## 7. Rujukan

[1] H. Cervantes and R. Kazman, *Designing Software Architectures: A Practical Approach*. Boston, MA, USA: Addison-Wesley, 2016.  
[2] L. Bass, P. Clements, and R. Kazman, *Software Architecture in Practice*, 4th ed. Boston, MA, USA: Addison-Wesley, 2021.  
[3] E. Gamma, R. Helm, R. Johnson, and J. Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*. Reading, MA, USA: Addison-Wesley, 1994.  
[4] M. Richards and N. Ford, *Fundamentals of Software Architecture*. Sebastopol, CA, USA: O'Reilly Media, 2020.  
[5] ISO/IEC, *Systems and Software Quality Requirements and Evaluation (SQuaRE)*, ISO/IEC 25010:2011, 2011.
