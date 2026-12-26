# ADR-003: Antrean Notifikasi Asinkron dengan Retry Otomatis (≤ 3x) dan Indeks Cek Tiket

| Field | Isi |
|---|---|
| **ID** | `ADR-003` |
| **Judul** | Antrean Notifikasi Asinkron dengan Retry Otomatis (≤ 3x) dan Indeks Cek Tiket |
| **Status** | Diterima (*Accepted*) |
| **Tanggal** | 23 Desember 2026 |
| **Pengambil Keputusan** | Kelompok 01 — Kelas C4 (`A1`, `A2`) |
| **Iterasi ADD 3.0** | Iterasi 3 ([`iterations/iterasi-03.md`](../iterations/iterasi-03.md)) |
| **Driver Terkait** | `QA-03`, `UC-01`, `UC-04`, `CON-01`, `CON-04`, `CRN-03` |

---

## 1. Konteks

- **Fakta lapangan:** Pelapor mengirim laporan dan melacak status di `/amanah/cek` (`evidence/observasi/ss-04-halaman-lacak-tiket.png`) menggunakan kode tiket `AMANAH-XXXXXX` tanpa login SSO (`CON-01`).
- **Masalah:** Dari wawancara `R1`, `R3`, dan `R5`, pelapor rentan lupa kode tiket jika tidak dikirimi notifikasi Email/WhatsApp, sementara unit kerja butuh pemberitahuan tugas baru. Namun, layanan Email/WhatsApp eksternal bisa lambat atau gagal sewaktu-waktu. Jika proses simpan laporan menunggu notifikasi selesai terkirim, laporan berisiko gagal tercatat saat banyak pelapor mengirim bersamaan.
- **Target (`QA-03`):** Pada simulasi **50 kiriman laporan + bukti `≤ 10 MB` secara bersamaan** saat gateway notifikasi lambat/gagal, **`≥ 99,9%`** tiket tetap berhasil tercatat, notifikasi dicoba ulang otomatis **`≤ 3 kali`**, dan pengecekan status di `/amanah/cek` selesai **`< 2 detik`**.

---

## 2. Alternatif yang Dipertimbangkan

| Alternatif | Penjelasan Singkat | Kelebihan | Kekurangan | Status |
|---|---|---|---|---|
| **Alternatif 3A: Kirim Notifikasi Langsung (Sinkron)** | Saat pelapor klik kirim, server simpan laporan lalu langsung menghubungi server Email/WA sebelum membalas pelapor. | Alur kode paling sederhana. | Jika server Email/WA lambat atau mati, permintaan pelapor ikut macet/gagal (*timeout*) saat 50 orang melapor bersamaan. Gagal memenuhi `QA-03`. | Ditolak |
| **Alternatif 3B: Cek Berkala dengan *Cron Job* (Tiap 5–10 Menit)** | Laporan disimpan dulu, lalu jadwal otomatis mengecek tabel setiap beberapa menit untuk mengirim notifikasi. | Tidak menghambat proses simpan laporan. | Pelapor harus menunggu terlalu lama untuk mendapat salinan kode tiket; pengecekan berulang membebani basis data utama. | Ditolak |
| **Alternatif 3C: Antrean Pesan Asinkron (*Message Queue*) + *Retry* ≤ 3x + Indeks Tiket** | Tiket langsung disimpan ke `ReportCoreDB` dan kode tiket langsung tampil; tugas kirim notifikasi ditaruh ke `NotificationQueueBroker` agar diproses di latar belakang oleh `NotificationWorker` (coba ulang maks 3x). Kolom `ticket_code` diberi indeks unik. | Pencatatan tiket tetap cepat & stabil (`≥ 99,9%`) walau gateway eksternal lambat/mati; kegagalan sementara otomatis dicoba ulang `≤ 3x`; `/amanah/cek` cepat (`< 2 detik`). | Notifikasi masuk ke pelapor dengan jeda beberapa detik dan butuh pemantauan antrean gagal (*Dead-Letter Queue*). | **Dipilih** |

---

## 3. Keputusan

Kami memutuskan untuk:
1. Memisahkan proses simpan laporan dari pengiriman notifikasi memakai pola **Producer–Consumer (Antrean Pesan)**:
   - Setelah tiket berhasil disimpan ke `ReportCoreDB`, `ReportService` langsung membalas pelapor dengan kode tiket `AMANAH-XXXXXX` lalu memasukkan pesan tugas notifikasi ke **`NotificationQueueBroker`**.
   - Untuk mode **Anonim**, sistem tidak mengirim notifikasi ke pelapor. Untuk mode **Rahasia**, notifikasi ke Staf Unit tidak boleh berisi nama/kontak pelapor.
2. Menjalankan **`NotificationWorker`** di latar belakang untuk mengirim pesan ke **`ExternalNotificationGateway`** (Email/WA) dengan aturan:
   - Jika gagal, coba ulang otomatis maksimal **3 kali** (*retry* `≤ 3x`).
   - Jika percobaan ke-3 tetap gagal, pindahkan pesan ke daftar antrean gagal (**DLQ / *Dead-Letter Queue***) agar bisa diperiksa admin tanpa menyumbat antrean utama.
3. Memberikan **indeks unik (`UNIQUE INDEX`)** pada kolom `ticket_code` di `ReportCoreDB` agar kueri cek status di `/amanah/cek` langsung menemukan data tiket tanpa membaca berkas bukti maupun `IdentityVaultDB` (`< 2 detik`).

---

## 4. Rasional

- **Memenuhi `QA-03` & `CRN-03`:** Gangguan pada gateway Email/WA terisolasi di jalur latar belakang sehingga tidak memengaruhi keberhasilan pencatatan 50 laporan bersamaan (`≥ 99,9%`).
- **Hemat sumber daya (`CON-04`):** Antrean pesan dan indeks basis data dapat dijalankan secara ringan tanpa infrastruktur server besar.

---

## 5. Konsekuensi

- **Positif:** Tiket tetap tercatat aman meski gateway lambat/mati; *retry* `≤ 3x` menangani gangguan jaringan sesaat; cek tiket `/amanah/cek` sangat cepat (`< 2 detik`).
- **Negatif / *Trade-off*:** Ada jeda beberapa detik sebelum Email/WA masuk (kompromi antara kecepatan simpan tiket vs pengiriman notifikasi seketika) dan perlu pengecekan rutin pesan gagal di DLQ.
- **Mitigasi:** Kode tiket `AMANAH-XXXXXX` tetap langsung ditampilkan di layar konfirmasi setelah laporan terkirim, sehingga pelapor tidak bergantung penuh pada notifikasi.

---

## 6. Kepatuhan dan Verifikasi

Keputusan ini telah dibuktikan secara empiris pada **Tahap 2 (`T28`)** melalui skenario tes otomatis `QA-03` pada Windows 11: `100%` (`50/50`) kiriman laporan + bukti bersamaan berhasil tercatat saat gateway lambat/gagal (`p95 220,819 ms`), `40` notifikasi terkirim dan `10` gagal permanen masuk DLQ tepat setelah `3x` percobaan ulang, serta waktu respons `/amanah/cek` rata-rata `4,228 ms` / p95 `15,257 ms` / maks `29,538 ms` (`< 2.000 ms`, [`evidence/hasil-pengujian/laporan-uji-t28.md`](../evidence/hasil-pengujian/laporan-uji-t28.md)).

---

## 7. Rujukan

[1] G. Hohpe and B. Woolf, *Enterprise Integration Patterns*. Boston, MA, USA: Addison-Wesley, 2003.  
[2] L. Bass, P. Clements, and R. Kazman, *Software Architecture in Practice*, 4th ed. Boston, MA, USA: Addison-Wesley, 2021.  
[3] M. Richards and N. Ford, *Fundamentals of Software Architecture*. Sebastopol, CA, USA: O'Reilly Media, 2020.  
[4] ISO/IEC, *Systems and Software Quality Requirements and Evaluation (SQuaRE)*, ISO/IEC 25010:2011, 2011.  
[5] Kelompok 01 C4, "Ringkasan Wawancara R1, R3, R5 dan Observasi `/amanah/cek`," `evidence/`, 2026.
