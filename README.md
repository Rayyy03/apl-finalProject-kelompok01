# Final Project — Arsitektur Perangkat Lunak

Proyek kelompok perancangan arsitektur perangkat lunak menggunakan **Attribute-Driven Design (ADD) 3.0**, sebagai kelanjutan studi kasus Kelompok I (UTS).

## Identitas proyek

- **Layanan:** [Nama layanan]
- **Kelas:** C4
- **Kelompok:** 01

| No. | Nama lengkap | Stambuk/NIM |
|---|---|---|
| 1 | Abrar Raynaldo Arifuddin | 13020240101 |
| 2 | Muh. Widhyadana Rafi'Putra | 13020240108 |
| 3 | Alif F. Fauzan | 13020240051 |

## Tujuan

Merancang arsitektur yang memenuhi kebutuhan fungsional utama, atribut kualitas, kendala, dan concern. Keputusan desain dijelaskan melalui perbandingan alternatif dan evaluasi berbasis bukti.

## Struktur repository yang disarankan

```text
.
├── README.md
├── adr/          # Architecture Decision Records
├── diagrams/     # Sumber dan hasil ekspor diagram
├── evaluation/   # Evaluasi ATAM/SAAM dan bukti pendukung
├── evidence/     # Bukti studi kasus yang sudah dianonimkan
└── report/       # Laporan akhir PDF
```

Setiap anggota memperbarui pekerjaannya di repository agar riwayat kontribusi dapat diperiksa.

## Alur pengerjaan

1. Tinjau konteks, tujuan desain, kebutuhan fungsional, skenario kualitas, kendala, dan concern.
2. Susun utility tree dan prioritaskan driver berdasarkan kepentingan bisnis serta kesulitan teknis (H/M/L).
3. Jalankan 3–4 iterasi ADD. Untuk setiap iterasi, pilih tujuan dan elemen, bandingkan minimal dua alternatif per driver, tetapkan elemen dan antarmuka, buat sketsa view, lalu tinjau hasil.
4. Konsolidasikan 4+1 views, diagram, pola, komponen, dan deployment.
5. Evaluasi dengan ATAM atau SAAM, dokumentasikan risiko, sensitivitas, trade-off, dan tindak lanjut.
6. Catat keputusan besar dalam ADR dan hubungkan driver prioritas tinggi dengan iterasi, keputusan, diagram, serta hasil evaluasi.

## Isi laporan

| Bab | Fokus |
|---|---|
| I | Masalah nyata, bukti, tujuan, ruang lingkup, stakeholder |
| II | Use case utama, skenario QA, utility tree, kendala, concern, daftar driver |
| III | Iterasi ADD, alternatif, keputusan, sketsa dan status driver |
| IV | 4+1 views, diagram, gaya/pola arsitektur, tiga pola desain, komponen dan cloud |
| V | Evaluasi, ADR dan matriks pelacakan |
| VI | Kesimpulan, risiko tersisa dan rekomendasi |

Gunakan ID konsisten seperti UC-01, QA-01, CON-01, CRN-01, dan ADR-001. Skenario QA mencakup sumber, stimulus, artefak, lingkungan, respons, dan ukuran respons. Gunakan ISO/IEC 25010 sebagai acuan atribut kualitas.

## Diagram dan keputusan

- Diagram konteks, utility tree, blueprint arsitektur, serta gambar gaya/pola arsitektur tersendiri.
- UML use case, class, component, deployment, sequence, activity, state machine, dan package.
- Minimal tiga pola desain dengan diagram kelas masing-masing.
- Gunakan notasi [UML 2.5.1](https://www.omg.org/spec/UML/2.5.1), legenda untuk diagram konseptual, dan penamaan yang konsisten.
- Simpan minimal satu ADR di `adr/` dan sertakan dalam laporan. Isi ID, judul, status, tanggal, konteks, alternatif, keputusan, rasional, konsekuensi, dan rujukan.

## Ketentuan pengumpulan

- Laporan PDF berisi 25–30 halaman BAB I–VI, maksimal 30 halaman termasuk diagram dan tabel utama. Cover, daftar isi/gambar/tabel, referensi, dan lampiran bukti tidak dihitung.
- A4, margin 2 cm, Calibri 11 pt, spasi 1,15. Pastikan diagram terbaca.
- Cover memuat logo resmi UMI dan identitas anggota.
- Referensi minimal lima sumber kredibel dengan sitasi IEEE.
- Lampiran A berisi ADR lengkap, B bukti studi kasus, C pembagian tugas dan kontribusi anggota.
- Nama PDF mengikuti `FinalProject_[Kelas]_[Kelompok]_[Layanan].pdf`.
- Kirim tautan repository ke LMS Kalam melalui berkas `FinalProject_[Bagian]_[Kelompok].txt`.

## Checklist

- [ ] Studi kasus dan bukti nyata tersedia.
- [ ] Driver, QA terukur, dan utility tree lengkap.
- [ ] 3–4 iterasi dan alternatif setiap driver terdokumentasi.
- [ ] Diagram dan tiga pola desain konsisten.
- [ ] Evaluasi, ADR, dan matriks pelacakan lengkap.
- [ ] Kontribusi setiap anggota tercatat.
- [ ] PDF dan akses repository diperiksa.

## Catatan bukti

Bedakan fakta, asumsi, target, dan hasil aktual. Jangan mengklaim hasil pengukuran tanpa bukti. Pada Lampiran C, catat tiap item pekerjaan, PIC, status (Selesai/Tunda/Gagal), bukti, serta alasan dan tindak lanjut bila diperlukan.
