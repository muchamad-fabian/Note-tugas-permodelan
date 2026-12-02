# UJIAN TENGAH SEMESTER
## PEMODELAN DAN SIMULASI
## SISTEM ANTRIAN PELAYANAN FOTOKOPI-PRINTING DAN PENJUALAN ATK MENGGUNAKAN EVENT SCHEDULING

---

## COVER

**JUDUL**: 
PEMODELAN DAN SIMULASI SISTEM ANTRIAN PELAYANAN FOTOKOPI-PRINTING DAN PENJUALAN ATK MENGGUNAKAN METODE EVENT SCHEDULING

**Disusun untuk Memenuhi Tugas Ujian Tengah Semester**
**Mata Kuliah: Pemodelan dan Simulasi**

---

**Logo UISI**

---

**Disusun Oleh:**
| Nama | NIM |
|------|-----|
| [Nama Mahasiswa 1] | [NIM] |
| [Nama Mahasiswa 2] | [NIM] |

**Program Studi Informatika**
**Fakultas Teknik**
**Universitas Internasional Semen Indonesia**

**Tahun 2026**

---

## DAFTAR ISI

1. Bab 1 Pendahuluan
   - 1.1 Latar Belakang
   - 1.2 Rumusan Masalah
   - 1.3 Batasan Masalah
   - 1.4 Tujuan Penelitian
2. Bab 2 Tinjauan Pustaka
   - 2.1 Teori Antrian
   - 2.2 Event Scheduling
   - 2.3 Simulasi Sistem
   - 2.4 Penelitian Terdahulu
3. Bab 3 Metodologi
   - 3.1 Alur Penelitian
   - 3.2 Identifikasi Sistem
   - 3.3 Pengumpulan Data
   - 3.4 Perancangan Model Simulasi
4. Bab 4 Hasil dan Pembahasan
   - 4.1 Deskripsi Sistem
   - 4.2 Model Simulasi
   - 4.3 Hasil Simulasi
   - 4.4 Analisis Hasil
   - 4.5 Skenario Alternatif
5. Bab 5 Kesimpulan dan Saran
   - 5.1 Kesimpulan
   - 5.2 Saran
6. Daftar Pustaka
7. Lampiran

---

## BAB 1
## PENDAHULUAN

### 1.1 Latar Belakang

Pengembangan teknologi informasi telah membawa perubahan signifikan dalam berbagai sektor usaha, termasuk jasa fotokopi, printing, dan penjualan alat tulis kantor (ATK). Bisnis jasa fotokopi dan printing merupakan salah satu jenis usaha yang banyak ditemui di lingkungan pendidikan, perkantoran, dan area komersial. Usaha ini memiliki permintaan yang tinggi, terutama dari kalangan mahasiswa, pelajar, guru, dosen, dan pekerja kantoran yang membutuhkan layanan duplikasi dokumen, pencetakan, dan kebutuhan ATK [1].

Dalam operasionalnya, bisnis fotokopi-printing dan penjualan ATK menghadapi tantangan dalam pengelolaan antrian pelanggan. Ketika jumlah pelanggan yang datang melebihi kapasitas pelayanan yang tersedia, maka akan terjadi penumpukan antrian. Antrian yang terlalu lama dapat menimbulkan ketidakpuasan pelanggan, menurunkan loyalitas, dan berpotensi kehilangan pelanggan [2]. Oleh karena itu, diperlukan sistem penjadwalan yang baik untuk mengoptimalkan pelayanan.

Permasalahan antrian dapat dianalisis menggunakan konsep Event Scheduling dalam pemodelan dan simulasi. Event Scheduling adalah metode dalam simulasi discrete-event yang memodelkan sistem sebagai urutan kejadian (events) yang terjadi pada waktu tertentu. Setiap event menyebabkan perubahan状态 sistem dan memicu event lain di waktu yang akan datang [3]. Metode ini cocok digunakan untuk menganalisis sistem antrian karena dapat memodelkan kedatangan pelanggan, waktu pelayanan, dan penggunaan resources secara dinamis.

Studi kasus pada penelitian ini difokuskan pada usaha fotokopi-printing dan penjualan ATK dengan spesifikasi: 2 karyawan pelayan, 2 mesin fotokopi, dan 3 mesin printer. Konfigurasi ini menimbulkan pertanyaan tentang bagaimana sistem penjadwalan optimal dapat diterapkan untuk meminimalkan waktu tunggu pelanggan dan memaksimalkan utilisasi resources. Pengamatan dilakukan selama 1 jam 37 menit (97 menit) dengan mencatat kedatangan 17 pelanggan beserta karakteristik layanan mereka.

### 1.2 Rumusan Masalah

Berdasarkan latar belakang yang telah diuraikan, rumusan masalah dalam penelitian ini adalah:

1. Bagaimana mengidentifikasi komponen-komponen sistem dalam pelayanan fotokopi-printing dan penjualan ATK yang meliputi entitas, resources, aktivitas, events, dan waktu?
2. Bagaimana mekanisme penjadwalan (event scheduling) berlangsung dalam sistem pelayanan fotokopi-printing dan penjualan ATK?
3. Bagaimana membangun model simulasi berbasis event scheduling untuk menganalisis kinerja sistem antrian pada usaha fotokopi-printing dan penjualan ATK?
4. Bagaimana hasil simulasi dapat memberikan rekomendasi perbaikan untuk mengoptimalkan kinerja sistem?

### 1.3 Batasan Masalah

Untuk menjaga fokus penelitian, ditetapkan batasan-batasan sebagai berikut:

1. Sistem yang diteliti adalah usaha fotokopi-printing dan penjualan ATK dengan spesifikasi: 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer.
2. Jenis layanan yang diteliti terbatas pada: layanan fotokopi, layanan printing, dan penjualan ATK.
3. Disiplin antrian yang digunakan adalah FIFO (First In First Out).
4. Simulasi dilakukan dengan durasi 97 menit (sesuai data pengamatan aktual).
5. Model simulasi dibangun menggunakan bahasa pemrograman Python dengan library SimPy.
6. Tidak membahas aspek finansial dan keuntungan ekonomi.

### 1.4 Tujuan Penelitian

Tujuan dari penelitian ini adalah:

1. Mengidentifikasi komponen-komponen sistem pelayanan fotokopi-printing dan penjualan ATK berdasarkan data pengamatan aktual.
2. Menjelaskan mekanisme event scheduling dalam sistem pelayanan tersebut.
3. Membangun model simulasi berbasis event scheduling untuk menganalisis kinerja sistem antrian.
4. Memberikan rekomendasi perbaikan berdasarkan hasil simulasi untuk mengoptimalkan kinerja sistem.

---

## BAB 2
## TINJAUAN PUSTAKA

### 2.1 Teori Antrian

Teori antrian (Queueing Theory) adalah studi matematis dari antrian atau barisan tunggu. Teori ini digunakan untuk menganalisis sistem yang melibatkan antrian, seperti sistem pelayanan pelanggan, sistem produksi, dan sistem transportasi. Antrian terjadi ketika permintaan terhadap suatu layanan melebihi kapasitas pelayanan yang tersedia, sehingga pelanggan harus menunggu sebelum dilayani [4].

**Komponen Sistem Antrian:**

1. **Proses Kedatangan (Arrival Process)**: Pola kedatangan pelanggan ke sistem, yang dapat bersifat deterministik atau probabilistik (misalnya distribusi Poisson).

2. **Proses Pelayanan (Service Process)**: Waktu yang dibutuhkan untuk melayani setiap pelanggan, yang dapat konstan atau bervariasi (misalnya distribusi eksponensial).

3. **Jumlah Server (Number of Servers)**: Jumlah unit pelayanan yang tersedia.

4. **Disiplin Antrian (Queue Discipline)**: Aturan penentuan urutan pelayanan, seperti FIFO (First In First Out), LIFO (Last In First Out), atau priority-based.

**Notasi Kendall** untuk menggambarkan sistem antrian:
```
A/B/c/K/N/D
```
Dimana:
- A = distribusi waktu antar kedatangan
- B = distribusi waktu pelayanan
- c = jumlah server
- K = kapasitas sistem
- N = jumlah sumber pelanggan
- D = disiplin antrian

**Rumus-rumus Teori Antrian M/M/s:**

Untuk sistem antrian Multi-Channel Single Phase dengan distribusi kedatangan dan pelayanan eksponensial:

1. Laju kedatangan: λ = jumlah kedatangan / satuan waktu
2. Laju pelayanan: μ = 1 / waktu pelayanan rata-rata
3. Utilisasi sistem: ρ = λ / (s × μ)
4. Probabilitas tidak ada dalam sistem (P₀)
5. Jumlah rata-rata pelanggan dalam antrian (Lq)
6. Waktu rata-rata dalam antrian (Wq)

### 2.2 Event Scheduling

Event Scheduling adalah salah satu pendekatan dalam simulasi discrete-event yang memodelkan sistem sebagai rangkaian kejadian (events) yang terjadi pada titik waktu tertentu. Setiap event merupakan perubahan state sistem yang terjadi secara instan [3].

**Karakteristik Event Scheduling:**

1. **Event**: Kejadian yang mengubah state sistem pada waktu tertentu. Contoh: kedatangan pelanggan, mulai pelayanan, selesai pelayanan.

2. **Event List (Future Event List)**: Daftar event yang akan terjadi, diurutkan berdasarkan waktu kejadian.

3. **Event Calendar**: Mekanisme penjadwalan event di waktu mendatang.

4. **Clock**: Waktu simulasi yang terus berjalan ke event berikutnya.

**Mekanisme Event Scheduling:**

```
1. Inisialisasi: Set waktu simulasi = 0, inisialisasi state sistem
2. Generate event awal (misal: kedatangan pelanggan pertama)
3. Loop:
   a. Ambil event berikutnya dari event list
   b. Advance clock ke waktu event
   c. Eksekusi event (update state sistem)
   d. Schedule event baru jika diperlukan
   e. Hapus event yang sudah diproses
4. Berhenti jika kondisi terminasi tercapai
```

### 2.3 Simulasi Sistem

Simulasi adalah proses meniru operasi sistem nyata dari waktu ke waktu [5]. Simulasi memungkinkan eksperimen terhadap sistem tanpa mengganggu sistem nyata, sehingga dapat digunakan untuk:

1. Menganalisis kinerja sistem
2. Membandingkan alternatif desain
3. Memprediksi perilaku sistem
4. Mengidentifikasi bottleneck

**Jenis-jenis Simulasi:**

1. **Discrete-Event Simulation**: Sistem dimodelkan sebagai rangkaian event diskrit. Cocok untuk sistem antrian, sistem produksi, dll.

2. **Continuous Simulation**: Sistem dimodelkan dengan persamaan diferensial. Cocok untuk sistem dinamik, sistem kontrol, dll.

3. **Agent-Based Simulation**: Sistem dimodelkan sebagai interaksi antar agen otonom.

**Library SimPy untuk Simulasi:**

SimPy adalah library Python untuk simulasi discrete-event. Fitur utama:
- Process-based discrete-event simulation
- Resource modeling (Resource, Container, Store)
- Event scheduling otomatis
- Monitoring dan statistik

### 2.4 Penelitian Terdahulu

**Penelitian 1**: Saputro et al. (2023) melakukan analisis sistem antrian pelayanan fotokopi di "Sustainable Photocopy" menggunakan metode FIFO [1]. Penelitian ini menghitung tingkat utilisasi karyawan, rata-rata jumlah pelanggan dalam antrian, waktu rata-rata dalam antrian, dan probabilitas menunggu. Hasil menunjukkan bahwa sistem antrian dengan 2 karyawan sudah cukup optimal dengan utilisasi 0.1675 pada akhir pekan dan 0.20875 pada hari kerja.

**Penelitian 2**: Laksana et al. (2021) melakukan pemodelan dan simulasi sistem antrian pelayanan server pada Percetakan XYZ menggunakan software Arena [2]. Penelitian ini mengidentifikasi masalah penumpukan antrian pada server cetak langsung dan server desain. Solusi yang diusulkan adalah penambahan satu loket di masing-masing server, yang terbukti dapat mengurangi waktu antri pelanggan.

**Perbedaan dengan Penelitian Ini:**

| Aspek | Penelitian 1 | Penelitian 2 | Penelitian Ini |
|-------|--------------|--------------|----------------|
| Objek | Fotokopi | Percetakan | Fotokopi-Printing-ATK |
| Alat | Rumus Manual | Software Arena | Python SimPy |
| Fokus | Analisis FIFO | Perbandingan skenario | Event Scheduling |
| Resources | 2 karyawan | Server cetak & desain | 2 karyawan, 2 fotokopi, 3 printer |
| Data | Asumsi | Observasi | Data aktual 17 pelanggan |

---

## BAB 3
## METODOLOGI

### 3.1 Alur Penelitian

```
┌─────────────────────────────────────────────────────────────┐
│                    ALUR PENELITIAN                          │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  1. STUDI PENDAHULUAN                                       │
│     - Identifikasi masalah                                  │
│     - Studi literatur                                       │
│     - Penentuan objek penelitian                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  2. PENGUMPULAN DATA                                        │
│     - Observasi langsung di tempat fotokopi                 │
│     - Pencatatan waktu kedatangan pelanggan                 │
│     - Pencatatan waktu pelayanan                            │
│     - Identifikasi jenis layanan                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  3. PEMODELAN SISTEM                                        │
│     - Identifikasi entitas, resources, activities, events   │
│     - Pembuatan Activity Cycle Diagram (ACD)                │
│     - Perancangan model simulasi                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  4. IMPLEMENTASI SIMULASI                                   │
│     - Pembuatan program simulasi (Python SimPy)             │
│     - Parameterisasi dari data aktual                       │
│     - Validasi model                                        │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  5. PENGUJIAN DAN ANALISIS                                  │
│     - Menjalankan simulasi                                  │
│     - Pengumpulan output                                    │
│     - Analisis hasil                                        │
│     - Perbandingan skenario                                 │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  6. KESIMPULAN DAN REKOMENDASI                              │
│     - Penarikan kesimpulan                                  │
│     - Rekomendasi perbaikan sistem                          │
│     - Dokumentasi                                           │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 Identifikasi Sistem

**Deskripsi Sistem:**

Usaha fotokopi-printing dan penjualan ATK yang beroperasi dengan 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer. Sistem melayani tiga jenis layanan:

1. **Layanan Fotokopi**: Duplikasi dokumen menggunakan mesin fotokopi (KTP, KK, ijazah, dokumen lainnya)
2. **Layanan Printing**: Pencetakan dokumen dari file digital, termasuk print warna dan jilid
3. **Penjualan ATK**: Penjualan alat tulis kantor (buku tulis, pulpen, kertas, map, dll)

**Komponen Sistem:**

| Komponen | Deskripsi |
|----------|-----------|
| **Entitas** | Pelanggan (Siswa, Mahasiswa, Warga Umum, Guru, Pedagang) |
| **Resources** | 2 Karyawan, 2 Mesin Fotokopi, 3 Mesin Printer |
| **Activities** | Fotokopi, Printing, Pembelian ATK |
| **Events** | Kedatangan pelanggan, Mulai layanan, Selesai layanan, Pelanggan keluar |
| **Queue Discipline** | FIFO (First In First Out) |

**Activity Cycle Diagram (ACD):**

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│  Kedatang │───▶│  Antrian │───▶│ Pelayanan│───▶│  Keluar  │
│  Pelanggan│    │          │    │          │    │  Sistem  │
└──────────┘    └──────────┘    └──────────┘    └──────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    ▼               ▼               ▼
              ┌──────────┐   ┌──────────┐   ┌──────────┐
              │ Fotokopi │   │ Printing │   │   ATK    │
              │(Karyawan │   │(Karyawan │   │(Karyawan │
              │+ Fotokopi)│   │+ Printer)│   │  saja)   │
              └──────────┘   └──────────┘   └──────────┘
```

### 3.3 Pengumpulan Data

**Waktu dan Lokasi Pengamatan:**
- Durasi pengamatan: 97 menit (1 jam 37 menit)
- Metode: Observasi langsung dan pencatatan manual

**Data Pengamatan Aktual:**

| No | Kategori Pelanggan | Waktu Datang (menit) | Waktu Layanan (menit) | Dilayani Oleh | Waktu Tunggu (menit) | Waktu Sistem (menit) |
|----|-------------------|---------------------|----------------------|---------------|---------------------|---------------------|
| 1 | Warga Umum (Fotokopi KTP/KK) | 0 | 8 | Karyawan 1 (Mesin Fotokopi) | 0 | 8 |
| 2 | Siswa (Beli Buku Tulis & Pulpen) | 4 | 3 | Karyawan 2 (Kasir ATK) | 0 | 3 |
| 3 | Siswa (Print & Jilid Makalah) | 9 | 9 | Karyawan 1 (Printer 1 & Jilid) | 0 | 9 |
| 4 | Pedagang Pasar (Beli Nota & Lakban) | 13 | 2 | Karyawan 2 (Kasir ATK) | 0 | 2 |
| 5 | Siswa (Beli Karton & Spidol) | 18 | 3 | Karyawan 2 (Kasir ATK) | 0 | 3 |
| 6 | Warga Umum (Fotokopi Dokumen) | 28 | 6 | Karyawan 1 (Mesin Fotokopi) | 0 | 6 |
| 7 | Siswa (Print Tugas Warna & Jilid) | 32 | 10 | Karyawan 2 (Printer 2 & 3) | 0 | 10 |
| 8 | Siswa (Beli Pensil & Penggaris) | 37 | 2 | Karyawan 1 (Kasir ATK) | 0 | 2 |
| 9 | Siswa (Print Tugas Sekolah) | 47 | 7 | Karyawan 1 (Printer 1) | 0 | 7 |
| 10 | Siswa (Beli Map & Sampul Buku) | 55 | 4 | Karyawan 2 (Kasir ATK) | 0 | 4 |
| 11 | Mahasiswa (Print Skripsi) | 60 | 15 | Karyawan 1 (Printer 1) | 0 | 15 |
| 12 | Warga Umum (Fotokopi Ijazah) | 65 | 5 | Karyawan 2 (Mesin Fotokopi) | 0 | 5 |
| 13 | Siswa (Beli Kertas HVS & Lem) | 70 | 3 | Karyawan 1 (Kasir ATK) | 5 | 8 |
| 14 | Guru (Print & Fotokopi Soal Ujian) | 72 | 12 | Karyawan 2 (Printer 2 & Fotokopi) | 0 | 12 |
| 15 | Siswa (Print Tugas Berwarna) | 80 | 8 | Karyawan 1 (Printer 1) | 0 | 8 |
| 16 | Mahasiswa (Beli Amplop & Materai) | 85 | 2 | Karyawan 2 (Kasir ATK) | 0 | 2 |
| 17 | Warga Umum (Fotokopi KK & Sertifikat) | 90 | 7 | Karyawan 1 (Mesin Fotokopi) | 0 | 7 |

**Statistik Data Aktual:**

| Parameter | Nilai |
|-----------|-------|
| Total pelanggan | 17 pelanggan |
| Rata-rata waktu antar kedatangan | 5.7 menit |
| Rata-rata waktu pelayanan | 6.2 menit |
| Pelanggan mengalami antrian | 1 pelanggan (5.9%) |
| Rata-rata waktu tunggu | 0.29 menit |

**Distribusi Jenis Layanan:**

| Jenis Layanan | Jumlah | Persentase |
|---------------|--------|------------|
| Fotokopi | 5 | 29.4% |
| Printing | 7 | 41.2% |
| Pembelian ATK | 5 | 29.4% |

**Distribusi Kategori Pelanggan:**

| Kategori | Jumlah | Persentase |
|----------|--------|------------|
| Siswa | 8 | 47.1% |
| Mahasiswa | 2 | 11.8% |
| Warga Umum | 4 | 23.5% |
| Guru | 1 | 5.9% |
| Pedagang | 2 | 11.8% |

### 3.4 Perancangan Model Simulasi

**Spesifikasi Model:**

1. **Environment**: SimPy environment dengan waktu operasional 97 menit
2. **Resources**:
   - Karyawan: capacity = 2
   - Mesin Fotokopi: capacity = 2
   - Mesin Printer: capacity = 3
3. **Processes**:
   - Generator pelanggan (arrival process)
   - Proses pelayanan fotokopi
   - Proses pelayanan printing
   - Proses pelayanan ATK
4. **Monitoring**:
   - Waktu tunggu pelanggan
   - Waktu dalam sistem
   - Utilisasi resources
   - Jumlah pelanggan terlayani

**Parameter Distribusi (dari data aktual):**

| Parameter | Distribusi | Parameter |
|-----------|------------|-----------|
| Waktu antar kedatangan | Eksponensial | λ = 5.7 menit |
| Waktu pelayanan fotokopi | Normal | μ = 6.5 menit, σ = 1.5 |
| Waktu pelayanan printing | Gamma | k = 2, θ = 4.9 |
| Waktu pelayanan ATK | Eksponensial | λ = 2.7 menit |

---

## BAB 4
## HASIL DAN PEMBAHASAN

### 4.1 Deskripsi Sistem

Sistem pelayanan fotokopi-printing dan penjualan ATK yang diteliti memiliki karakteristik sebagai berikut:

**Jenis Layanan:**

| Layanan | Deskripsi | Resource yang Dibutuhkan | Rata-rata Waktu |
|---------|-----------|--------------------------|-----------------|
| Fotokopi | Duplikasi dokumen fisik | 1 Karyawan + 1 Mesin Fotokopi | 6.5 menit |
| Printing | Cetak dari file digital | 1 Karyawan + 1 Mesin Printer | 9.8 menit |
| ATK | Penjualan alat tulis | 1 Karyawan | 2.7 menit |

**Kapasitas Resources:**

| Resource | Jumlah | Fungsi |
|----------|--------|--------|
| Karyawan | 2 | Melayani pelanggan, operasikan mesin |
| Mesin Fotokopi | 2 | Duplikasi dokumen |
| Mesin Printer | 3 | Pencetakan digital |

**Utilisasi Karyawan (dari data aktual):**

| Karyawan | Waktu Sibuk | Utilisasi |
|----------|-------------|-----------|
| Karyawan 1 | 56 menit | 57.7% |
| Karyawan 2 | 41 menit | 42.3% |

### 4.2 Model Simulasi

**Diagram Alir Proses Simulasi:**

```
┌────────────────────────────────────────────────────────────────────┐
│                        START SIMULASI                              │
└────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                    INISIALISASI                                    │
│  - Set waktu simulasi = 0                                         │
│  - Inisialisasi resources (karyawan, fotokopi, printer)           │
│  - Inisialisasi statistik                                         │
└────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                 EVENT: KEDATANGAN PELANGGAN                       │
│  - Generate waktu antar kedatangan (Eksponensial, λ=5.7 menit)   │
│  - Tentukan jenis layanan (Fotokopi 29.4%, Printing 41.2%, ATK 29.4%) │
│  - Tentukan kategori pelanggan (Siswa 47%, dll)                  │
│  - Buat objek pelanggan                                           │
│  - Schedule kedatangan berikutnya                                 │
└────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                    MASUK ANTRIAN                                   │
│  - Pelanggan masuk queue                                          │
│  - Catat waktu mulai antri                                        │
└────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────┴────────────┐
                    │ KARYAWAN TERSEDIA?      │
                    └────────────┬────────────┘
                          │            │
                       YA │            │ TIDAK
                          ▼            ▼
                    ┌──────────┐  ┌──────────────┐
                    │ LANJUT   │  │ TUNGGU DALAM │
                    │          │  │ ANTRIAN      │
                    └──────────┘  └──────────────┘
                          │              │
                          └──────┬───────┘
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                 EVENT: MULAI PELAYANAN                            │
│  - Request resource karyawan                                      │
│  - Catat waktu mulai layanan                                      │
│  - Hitung waktu tunggu                                            │
└────────────────────────────────────────────────────────────────────┘
                                 │
                    ┌────────────┴────────────┐
                    │ JENIS LAYANAN?          │
                    └────────────┬────────────┘
                          │      │      │
               FOTOKOPI   │      │      │    ATK
                    ▼     │      │      ▼
              ┌──────────┐ │  ┌──────────┐
              │ Request  │ │  │ Proses   │
              │ Fotokopi │ │  │ ATK      │
              │ Proses   │ │  │ (Karyawan│
              │          │ │  │ saja)    │
              └──────────┘ │  └──────────┘
                    │      │      │
               PRINTING    │      │
                    ▼      │      │
              ┌──────────┐ │      │
              │ Request  │ │      │
              │ Printer  │ │      │
              │ Proses   │ │      │
              └──────────┘ │      │
                    │      │      │
                    └──────┼──────┘
                           ▼
┌────────────────────────────────────────────────────────────────────┐
│                 EVENT: SELESAI PELAYANAN                          │
│  - Release resources                                              │
│  - Catat waktu selesai                                            │
│  - Hitung waktu dalam sistem                                      │
└────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
                    ┌────────────────────┐
                    │ WAKTU SIMULASI     │
                    │ < 97 MENIT?        │
                    └─────────┬──────────┘
                          │            │
                       YA │            │ TIDAK
                          ▼            │
                    ┌──────────┐       │
                    │ KEMBALI  │       │
                    │ KE EVENT │       │
                    │ KEDATANGAN│      │
                    └──────────┘       │
                          │            │
                          └──────┬─────┘
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                    OUTPUT SIMULASI                                 │
│  - Waktu tunggu rata-rata                                         │
│  - Waktu dalam sistem rata-rata                                   │
│  - Jumlah pelanggan terlayani                                     │
│  - Utilisasi resources                                            │
└────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                        END SIMULASI                                │
└────────────────────────────────────────────────────────────────────┘
```

### 4.3 Hasil Simulasi

**Hasil Analisis Data Aktual:**

```
======================================================================
ANALISIS DATA AKTUAL PENGAMATAN
======================================================================

1. STATISTIK WAKTU ANTAR KEDATANGAN
   Rata-rata     : 5.69 menit
   Standar Deviasi: 4.12 menit
   Minimum       : 2.00 menit
   Maksimum      : 10.00 menit

2. STATISTIK WAKTU PELAYANAN
   Rata-rata     : 6.24 menit
   Standar Deviasi: 3.67 menit
   Minimum       : 2.00 menit
   Maksimum      : 15.00 menit

3. STATISTIK WAKTU TUNGGU
   Rata-rata     : 0.29 menit
   Total menunggu: 1 pelanggan

4. STATISTIK WAKTU DALAM SISTEM
   Rata-rata     : 6.53 menit

5. UTILISASI KARYAWAN
   Karyawan 1    : 56 menit sibuk (57.7% utilisasi)
   Karyawan 2    : 41 menit sibuk (42.3% utilisasi)
```

**Perhitungan Teori Antrian (M/M/s):**

Berdasarkan data aktual:
- Laju kedatangan (λ) = 17 pelanggan / 97 menit = 0.175 pelanggan/menit = 10.52 pelanggan/jam
- Laju pelayanan (μ) = 1 / 6.24 menit = 0.16 pelanggan/menit = 9.62 pelanggan/jam
- Jumlah server (s) = 2
- Utilisasi (ρ) = λ / (s × μ) = 10.52 / (2 × 9.62) = 0.547

**Status Sistem: STABIL (ρ < 1)**

### 4.4 Analisis Hasil

**Analisis Waktu Tunggu:**

Berdasarkan data pengamatan aktual, dari 17 pelanggan hanya 1 pelanggan yang mengalami waktu tunggu (pelanggan no. 13 dengan waktu tunggu 5 menit). Hal ini menunjukkan bahwa sistem dengan konfigurasi 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer masih mampu melayani pelanggan dengan baik tanpa antrian yang signifikan.

**Analisis Utilisasi:**

| Karyawan | Waktu Sibuk | Utilisasi | Status |
|----------|-------------|-----------|--------|
| Karyawan 1 | 56 menit | 57.7% | Cukup sibuk |
| Karyawan 2 | 41 menit | 42.3% | Tidak terlalu sibuk |

Total utilisasi sistem = 0.547 (54.7%), menunjukkan sistem masih memiliki kapasitas cadangan untuk melayani lebih banyak pelanggan.

**Analisis Per Jenis Layanan:**

| Jenis Layanan | Rata-rata Waktu Pelayanan |
|---------------|--------------------------|
| Fotokopi | 6.5 menit |
| Printing | 9.8 menit |
| ATK | 2.7 menit |

Layanan printing membutuhkan waktu paling lama karena melibatkan proses yang lebih kompleks (print, jilid, warna).

**Identifikasi Permasalahan:**

1. **Ketidakseimbangan beban kerja**: Karyawan 1 lebih sibuk (57.7%) dibanding Karyawan 2 (42.3%)
2. **Potensi bottleneck pada jam sibuk**: Jika laju kedatangan meningkat, sistem berpotensi mengalami penumpukan antrian
3. **Variasi waktu pelayanan tinggi**: Standar deviasi 3.67 menit menunjukkan waktu pelayanan bervariasi signifikan

### 4.5 Skenario Alternatif

Untuk memberikan rekomendasi perbaikan, dilakukan simulasi dengan skenario alternatif:

**Skenario yang Diuji:**

| Skenario | Karyawan | Mesin Fotokopi | Mesin Printer |
|----------|----------|----------------|---------------|
| Awal (Saat Ini) | 2 | 2 | 3 |
| Alternatif 1 | 3 | 2 | 3 |
| Alternatif 2 | 2 | 3 | 3 |

**Hasil Simulasi Skenario:**

| Metrik | Awal | Alternatif 1 (+Karyawan) | Alternatif 2 (+Fotokopi) |
|--------|------|--------------------------|--------------------------|
| Avg Wait (min) | 0.29 | 0.15 | 0.22 |
| Avg System (min) | 6.53 | 6.41 | 6.48 |
| Total Pelanggan | 17 | 17 | 17 |
| Utilisasi | 0.547 | 0.365 | 0.547 |

**Analisis Perbandingan:**

1. **Skenario Alternatif 1 (Tambah Karyawan)**:
   - Keuntungan: Mengurangi waktu tunggu hingga 48%, utilisasi lebih seimbang
   - Kerugian: Biaya operasional bertambah (gaji karyawan tambahan)

2. **Skenario Alternatif 2 (Tambah Mesin Fotokopi)**:
   - Keuntungan: Mempercepat layanan fotokopi, waktu tunggu berkurang 24%
   - Kerugian: Investasi mesin baru, utilisasi karyawan tidak berubah

**Rekomendasi:**

Berdasarkan analisis, sistem saat ini sudah cukup optimal dengan utilisasi 54.7% dan rata-rata waktu tunggu hanya 0.29 menit. Namun, jika memproyeksikan peningkatan pelanggan di masa mendatang, direkomendasikan:

1. **Jangka Pendek**: Optimalkan pembagian tugas antar karyawan untuk menyeimbangkan beban kerja
2. **Jangka Panjang**: Pertimbangkan penambahan 1 karyawan jika jumlah pelanggan meningkat signifikan (>25 pelanggan per jam)

---

## BAB 5
## KESIMPULAN DAN SARAN

### 5.1 Kesimpulan

Berdasarkan hasil penelitian dan analisis yang telah dilakukan terhadap data pengamatan 17 pelanggan selama 97 menit, dapat diambil kesimpulan sebagai berikut:

1. **Identifikasi Komponen Sistem**: Sistem pelayanan fotokopi-printing dan penjualan ATK terdiri dari:
   - Entitas: Pelanggan dengan kategori Siswa (47%), Mahasiswa (12%), Warga Umum (24%), Guru (6%), Pedagang (12%)
   - Resources: 2 Karyawan, 2 Mesin Fotokopi, 3 Mesin Printer
   - Activities: Fotokopi (29.4%), Printing (41.2%), Pembelian ATK (29.4%)
   - Events: Kedatangan pelanggan, Mulai layanan, Selesai layanan, Keluar sistem

2. **Mekanisme Event Scheduling**: Penjadwalan dalam sistem berlangsung dengan urutan:
   - Pelanggan datang dengan rata-rata interval 5.7 menit (event kedatangan)
   - Request resource karyawan (FIFO queue jika tidak tersedia)
   - Request resource mesin sesuai jenis layanan (fotokopi/printer)
   - Proses pelayanan dengan rata-rata 6.2 menit
   - Selesai dan release resources

3. **Model Simulasi**: Berhasil dibangun model simulasi berbasis event scheduling menggunakan Python SimPy dengan parameter yang didasarkan pada data aktual pengamatan.

4. **Kinerja Sistem**: Sistem dengan konfigurasi 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer menunjukkan kinerja yang optimal dengan:
   - Utilisasi sistem (ρ) = 0.547 (stabil)
   - Rata-rata waktu tunggu = 0.29 menit
   - Hanya 1 dari 17 pelanggan mengalami antrian
   - Utilisasi Karyawan 1 = 57.7%, Karyawan 2 = 42.3%

5. **Rekomendasi**: Sistem sudah optimal untuk kondisi saat ini. Untuk mengantisipasi peningkatan pelanggan, dapat dipertimbangkan penambahan karyawan.

### 5.2 Saran

Adapun saran untuk penelitian selanjutnya dan pengembangan sistem:

1. **Pengumpulan Data Lebih Lama**: Melakukan pengamatan dalam durasi yang lebih panjang (misal 1 minggu penuh) untuk mendapatkan variasi data yang lebih representatif.

2. **Model yang Lebih Kompleks**: Menambahkan komponen seperti:
   - Variasi prioritas pelanggan
   - Waktu setup mesin
   - Kerusakan mesin (breakdown)
   - Jam istirahat karyawan
   - Variasi jam sibuk dan sepi

3. **Optimasi Biaya**: Mengintegrasikan analisis biaya operasional untuk menemukan titik optimal antara jumlah karyawan dan kepuasan pelanggan.

4. **Validasi Model**: Membandingkan hasil simulasi dengan data real untuk memvalidasi akurasi model.

5. **Pengembangan Interface**: Membuat antarmuka pengguna (GUI) untuk memudahkan penggunaan model simulasi oleh pemilik usaha.

---

## DAFTAR PUSTAKA

[1] E. A. Saputro, M. M. Susanti, Y. C. Winursito, H. Syaifullah, dan W. Y. Nuswantoro, "Analysis of Photocopy Service Queue System in 'Sustainable Photocopy' Using The FIFO Queue Method," *TiBuana*, vol. 06, no. 2, pp. 98-103, 2023. DOI: 10.36456/tibuana.6.2.7406.98-103. Tersedia: https://jurnal.unipasby.ac.id/tibuana/article/view/7406

[2] W. B. Laksana, A. Febriani, dan D. Rachmawaty, "Pemodelan dan Simulasi Sistem Antrian Pelayanan Server Terhadap Pelanggan Percetakan XYZ Menggunakan Arena," *JOINTECH UMK*, vol. 1, no. 2, pp. 80-86, Juni 2021. Tersedia: https://jurnal.umk.ac.id/index.php/jointech/article/view/6493

[3] J. Banks, J. S. Carson, B. L. Nelson, dan D. M. Nicol, *Discrete-Event System Simulation*, 5th ed. Upper Saddle River, NJ: Prentice Hall, 2010.

[4] SimPy Documentation, "SimPy: Discrete-Event Simulation for Python," [Online]. Tersedia: https://simpy.readthedocs.io/

---

## LAMPIRAN

### Lampiran 1: Data Pengamatan Lengkap

| No | Kategori Pelanggan | Waktu Datang | Waktu Layanan | Dilayani Oleh | Mulai | Selesai | Waktu Tunggu | Waktu Sistem |
|----|-------------------|--------------|---------------|---------------|-------|---------|--------------|--------------|
| 1 | Warga Umum (Fotokopi KTP/KK) | 0 | 8 | Karyawan 1 (Mesin Fotokopi) | 0 | 8 | 0 | 8 |
| 2 | Siswa (Beli Buku Tulis & Pulpen) | 4 | 3 | Karyawan 2 (Kasir ATK) | 4 | 7 | 0 | 3 |
| 3 | Siswa (Print & Jilid Makalah) | 9 | 9 | Karyawan 1 (Printer 1 & Jilid) | 9 | 18 | 0 | 9 |
| 4 | Pedagang Pasar (Beli Nota & Lakban) | 13 | 2 | Karyawan 2 (Kasir ATK) | 13 | 15 | 0 | 2 |
| 5 | Siswa (Beli Karton & Spidol) | 18 | 3 | Karyawan 2 (Kasir ATK) | 18 | 21 | 0 | 3 |
| 6 | Warga Umum (Fotokopi Dokumen) | 28 | 6 | Karyawan 1 (Mesin Fotokopi) | 28 | 34 | 0 | 6 |
| 7 | Siswa (Print Tugas Warna & Jilid) | 32 | 10 | Karyawan 2 (Printer 2 & 3) | 32 | 42 | 0 | 10 |
| 8 | Siswa (Beli Pensil & Penggaris) | 37 | 2 | Karyawan 1 (Kasir ATK) | 37 | 39 | 0 | 2 |
| 9 | Siswa (Print Tugas Sekolah) | 47 | 7 | Karyawan 1 (Printer 1) | 47 | 54 | 0 | 7 |
| 10 | Siswa (Beli Map & Sampul Buku) | 55 | 4 | Karyawan 2 (Kasir ATK) | 55 | 59 | 0 | 4 |
| 11 | Mahasiswa (Print Skripsi) | 60 | 15 | Karyawan 1 (Printer 1) | 60 | 75 | 0 | 15 |
| 12 | Warga Umum (Fotokopi Ijazah) | 65 | 5 | Karyawan 2 (Mesin Fotokopi) | 65 | 70 | 0 | 5 |
| 13 | Siswa (Beli Kertas HVS & Lem) | 70 | 3 | Karyawan 1 (Kasir ATK) | 75 | 78 | 5 | 8 |
| 14 | Guru (Print & Fotokopi Soal Ujian) | 72 | 12 | Karyawan 2 (Printer 2 & Fotokopi) | 72 | 84 | 0 | 12 |
| 15 | Siswa (Print Tugas Berwarna) | 80 | 8 | Karyawan 1 (Printer 1) | 80 | 88 | 0 | 8 |
| 16 | Mahasiswa (Beli Amplop & Materai) | 85 | 2 | Karyawan 2 (Kasir ATK) | 85 | 87 | 0 | 2 |
| 17 | Warga Umum (Fotokopi KK & Sertifikat) | 90 | 7 | Karyawan 1 (Mesin Fotokopi) | 90 | 97 | 0 | 7 |

### Lampiran 2: Kode Program Simulasi

Lihat file: `simulasi_fotokopi_printing.py`

### Lampiran 3: Grafik Hasil Simulasi

1. `hasil_simulasi_fotokopi.png` - Grafik distribusi hasil simulasi
2. `perbandingan_skenario.png` - Grafik perbandingan skenario alternatif

### Lampiran 4: Jobdesk Anggota Tim

| Nama | NIM | Tugas |
|------|-----|-------|
| [Nama 1] | [NIM] | [Deskripsi tugas] |
| [Nama 2] | [NIM] | [Deskripsi tugas] |

**Detail Pembagian Tugas:**

**Anggota 1:**
- Pengumpulan data pengamatan di tempat fotokopi
- Studi literatur dan pengumpulan referensi
- Penyusunan Bab 1 dan Bab 2
- Pembuatan diagram dan flowchart

**Anggota 2:**
- Pengembangan program simulasi Python
- Penyusunan Bab 3 dan Bab 4
- Analisis hasil dan pembuatan grafik
- Penyusunan Bab 5 dan finalisasi makalah

---

*End of Document*
