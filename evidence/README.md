# Bukti Studi Kasus dan Hasil Pengujian (`evidence/`)

Folder ini menyimpan seluruh bukti empiris studi kasus **Layanan Pengaduan dan Pelaporan AMANAH UMI** (`https://umi.ac.id/amanah`) untuk **Lampiran B** laporan akhir.

---

## Pedoman Integritas & Anonimisasi Bukti

1. **Tanpa Identitas Pribadi (PII):** Seluruh tangkapan layar formulir diambil dalam keadaan kolom identitas kosong; responden wawancara ditulis berdasarkan perannya saja (*mahasiswa semester 5*, *staf admin pengelola*, *staf unit kerja*).
2. **Pengumpulan Non-Intrusif:** Observasi dilakukan melalui penggunaan normal antarmuka publik tanpa melakukan uji penetrasi pada sistem produksi UMI.
3. **Pemisahan Fakta dan Hasil Uji:** Pengujian keamanan (`HTTP 403`), beban 50 kiriman, dan *retry* antrean (`T28`) dilakukan **hanya** terhadap prototipe mandiri kelompok pada folder `prototype/`, bukan terhadap server produksi `umi.ac.id`.

---

## Katalog Subfolder Bukti

| Subfolder | Isi | Status |
|---|---|---|
| [`wawancara/`](wawancara/) | 5 ringkasan wawancara teranonimkan (`wawancara-01.md` s.d. `wawancara-05.md`) yang diadaptasi dari studi lapangan UTS Kelompok 01 | **Tersedia (Tahap 1)** |
| [`observasi/`](observasi/) | 4 tangkapan layar formulir & pelacakan tiket AMANAH UMI (`ss-01` s.d. `ss-04`) disertai [`catatan-observasi.md`](observasi/catatan-observasi.md) | **Tersedia (Tahap 1)** |
| [`hasil-pengujian/`](hasil-pengujian/) | Tangkapan layar PowerShell Windows 11 ([`ss-05-hasil-uji-t28-windows11.png`](hasil-pengujian/ss-05-hasil-uji-t28-windows11.png)), log JSON ([`hasil-uji-t28.json`](hasil-pengujian/hasil-uji-t28.json)), dan laporan hasil uji aktual `QA-01`–`QA-03` ([`laporan-uji-t28.md`](hasil-pengujian/laporan-uji-t28.md)) | **Tersedia (Tahap 2)** |
