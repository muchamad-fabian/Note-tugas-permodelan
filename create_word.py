# Script untuk membuat file Word dan grafik
from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import matplotlib.pyplot as plt
import numpy as np

# Data pengamatan aktual
DATA_AKTUAL = [
    (1, "Warga Umum (Fotokopi KTP/KK)", 0, 8, "Karyawan 1 (Mesin Fotokopi)", 0, 8, 0, 8),
    (2, "Siswa (Beli Buku Tulis & Pulpen)", 4, 3, "Karyawan 2 (Kasir ATK)", 4, 7, 0, 3),
    (3, "Siswa (Print & Jilid Makalah)", 9, 9, "Karyawan 1 (Printer 1 & Jilid)", 9, 18, 0, 9),
    (4, "Pedagang Pasar (Beli Nota & Lakban)", 13, 2, "Karyawan 2 (Kasir ATK)", 13, 15, 0, 2),
    (5, "Siswa (Beli Karton & Spidol)", 18, 3, "Karyawan 2 (Kasir ATK)", 18, 21, 0, 3),
    (6, "Warga Umum (Fotokopi Dokumen)", 28, 6, "Karyawan 1 (Mesin Fotokopi)", 28, 34, 0, 6),
    (7, "Siswa (Print Tugas Warna & Jilid)", 32, 10, "Karyawan 2 (Printer 2 & 3)", 32, 42, 0, 10),
    (8, "Siswa (Beli Pensil & Penggaris)", 37, 2, "Karyawan 1 (Kasir ATK)", 37, 39, 0, 2),
    (9, "Siswa (Print Tugas Sekolah)", 47, 7, "Karyawan 1 (Printer 1)", 47, 54, 0, 7),
    (10, "Siswa (Beli Map & Sampul Buku)", 55, 4, "Karyawan 2 (Kasir ATK)", 55, 59, 0, 4),
    (11, "Mahasiswa (Print Skripsi)", 60, 15, "Karyawan 1 (Printer 1)", 60, 75, 0, 15),
    (12, "Warga Umum (Fotokopi Ijazah)", 65, 5, "Karyawan 2 (Mesin Fotokopi)", 65, 70, 0, 5),
    (13, "Siswa (Beli Kertas HVS & Lem)", 70, 3, "Karyawan 1 (Kasir ATK)", 75, 78, 5, 8),
    (14, "Guru (Print & Fotokopi Soal Ujian)", 72, 12, "Karyawan 2 (Printer 2 & Fotokopi)", 72, 84, 0, 12),
    (15, "Siswa (Print Tugas Berwarna)", 80, 8, "Karyawan 1 (Printer 1)", 80, 88, 0, 8),
    (16, "Mahasiswa (Beli Amplop & Materai)", 85, 2, "Karyawan 2 (Kasir ATK)", 85, 87, 0, 2),
    (17, "Warga Umum (Fotokopi KK & Sertifikat)", 90, 7, "Karyawan 1 (Mesin Fotokopi)", 90, 97, 0, 7),
]

def set_cell_border(cell, **kwargs):
    """Set cell border"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ['top', 'left', 'bottom', 'right']:
        if edge in kwargs:
            element = OxmlElement(f'w:{edge}')
            element.set(qn('w:val'), kwargs[edge].get('val', 'single'))
            element.set(qn('w:sz'), str(kwargs[edge].get('sz', 4)))
            element.set(qn('w:color'), kwargs[edge].get('color', '000000'))
            tcBorders.append(element)
    tcPr.append(tcBorders)

def create_graphs():
    """Membuat grafik untuk makalah"""
    
    # Data untuk grafik
    waktu_layanan = [d[3] for d in DATA_AKTUAL]
    waktu_tunggu = [d[7] for d in DATA_AKTUAL]
    waktu_sistem = [d[8] for d in DATA_AKTUAL]
    
    # Distribusi jenis layanan
    fotokopi = sum(1 for d in DATA_AKTUAL if 'Fotokopi' in d[1])
    printing = sum(1 for d in DATA_AKTUAL if 'Print' in d[1])
    atk = sum(1 for d in DATA_AKTUAL if 'Beli' in d[1])
    
    # Distribusi kategori pelanggan
    siswa = sum(1 for d in DATA_AKTUAL if 'Siswa' in d[1])
    mahasiswa = sum(1 for d in DATA_AKTUAL if 'Mahasiswa' in d[1])
    warga = sum(1 for d in DATA_AKTUAL if 'Warga' in d[1])
    guru = sum(1 for d in DATA_AKTUAL if 'Guru' in d[1])
    pedagang = sum(1 for d in DATA_AKTUAL if 'Pedagang' in d[1])
    
    # Buat figure dengan 4 subplot
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Plot 1: Waktu Layanan per Pelanggan
    ax1 = axes[0, 0]
    ax1.bar(range(1, 18), waktu_layanan, color='steelblue', edgecolor='black')
    ax1.axhline(np.mean(waktu_layanan), color='red', linestyle='--', 
               label=f'Rata-rata: {np.mean(waktu_layanan):.2f} menit')
    ax1.set_xlabel('Nomor Pelanggan', fontsize=10)
    ax1.set_ylabel('Waktu Layanan (menit)', fontsize=10)
    ax1.set_title('Waktu Layanan Setiap Pelanggan', fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Distribusi Jenis Layanan (Pie Chart)
    ax2 = axes[0, 1]
    labels = ['Fotokopi', 'Printing', 'ATK']
    sizes = [fotokopi, printing, atk]
    colors = ['#66b3ff', '#99ff99', '#ffcc99']
    explode = (0.05, 0.05, 0.05)
    ax2.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%', 
            colors=colors, startangle=90, shadow=True)
    ax2.set_title('Distribusi Jenis Layanan', fontsize=12)
    
    # Plot 3: Distribusi Kategori Pelanggan
    ax3 = axes[1, 0]
    kategori = ['Siswa', 'Mahasiswa', 'Warga Umum', 'Guru', 'Pedagang']
    jumlah = [siswa, mahasiswa, warga, guru, pedagang]
    bars = ax3.bar(kategori, jumlah, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'], 
                   edgecolor='black')
    ax3.set_xlabel('Kategori Pelanggan', fontsize=10)
    ax3.set_ylabel('Jumlah', fontsize=10)
    ax3.set_title('Distribusi Kategori Pelanggan', fontsize=12)
    ax3.grid(True, alpha=0.3, axis='y')
    for bar, val in zip(bars, jumlah):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                str(val), ha='center', va='bottom', fontsize=10)
    
    # Plot 4: Waktu dalam Sistem per Pelanggan
    ax4 = axes[1, 1]
    ax4.bar(range(1, 18), waktu_sistem, color='coral', edgecolor='black')
    ax4.axhline(np.mean(waktu_sistem), color='red', linestyle='--',
               label=f'Rata-rata: {np.mean(waktu_sistem):.2f} menit')
    ax4.set_xlabel('Nomor Pelanggan', fontsize=10)
    ax4.set_ylabel('Waktu dalam Sistem (menit)', fontsize=10)
    ax4.set_title('Waktu dalam Sistem Setiap Pelanggan', fontsize=12)
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('grafik_hasil_simulasi.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print("Grafik disimpan: grafik_hasil_simulasi.png")
    
    # Buat grafik utilisasi karyawan
    fig2, ax = plt.subplots(figsize=(8, 5))
    karyawan = ['Karyawan 1', 'Karyawan 2']
    utilisasi = [57.7, 42.3]
    bars = ax.bar(karyawan, utilisasi, color=['#3498db', '#2ecc71'], edgecolor='black', width=0.5)
    ax.set_ylabel('Utilisasi (%)', fontsize=12)
    ax.set_title('Utilisasi Karyawan', fontsize=14)
    ax.set_ylim(0, 100)
    ax.grid(True, alpha=0.3, axis='y')
    for bar, val in zip(bars, utilisasi):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f'{val}%', ha='center', va='bottom', fontsize=11, fontweight='bold')
    plt.tight_layout()
    plt.savefig('grafik_utilisasi.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print("Grafik disimpan: grafik_utilisasi.png")

def create_document():
    """Membuat dokumen Word"""
    
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    
    # ==================== COVER ====================
    # Judul
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("UJIAN TENGAH SEMESTER")
    run.bold = True
    run.font.size = Pt(14)
    
    doc.add_paragraph()
    
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("PEMODELAN DAN SIMULASI")
    run.bold = True
    run.font.size = Pt(14)
    
    doc.add_paragraph()
    
    judul = doc.add_paragraph()
    judul.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = judul.add_run("SISTEM ANTRIAN PELAYANAN FOTOKOPI-PRINTING DAN PENJUALAN ATK MENGGUNAKAN METODE EVENT SCHEDULING")
    run.bold = True
    run.font.size = Pt(14)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Logo placeholder
    logo_p = doc.add_paragraph()
    logo_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = logo_p.add_run("[LOGO UISI]")
    run.font.size = Pt(12)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Disusun oleh
    info = doc.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info.add_run("Disusun Oleh:\n").bold = True
    info.add_run("[Nama Mahasiswa 1]\n[NIM]\n\n")
    info.add_run("[Nama Mahasiswa 2]\n[NIM]")
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    # Program Studi
    prodi = doc.add_paragraph()
    prodi.alignment = WD_ALIGN_PARAGRAPH.CENTER
    prodi.add_run("Program Studi Informatika\nFakultas Teknik\nUniversitas Internasional Semen Indonesia\n\nTahun 2026")
    
    # Page break
    doc.add_page_break()
    
    # ==================== DAFTAR ISI ====================
    toc_title = doc.add_paragraph()
    run = toc_title.add_run("DAFTAR ISI")
    run.bold = True
    run.font.size = Pt(14)
    toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    toc_items = [
        ("BAB 1 PENDAHULUAN", 3),
        ("   1.1 Latar Belakang", 3),
        ("   1.2 Rumusan Masalah", 4),
        ("   1.3 Batasan Masalah", 4),
        ("   1.4 Tujuan Penelitian", 5),
        ("BAB 2 TINJAUAN PUSTAKA", 5),
        ("   2.1 Teori Antrian", 5),
        ("   2.2 Event Scheduling", 6),
        ("   2.3 Simulasi Sistem", 7),
        ("   2.4 Penelitian Terdahulu", 7),
        ("BAB 3 METODOLOGI", 8),
        ("   3.1 Alur Penelitian", 8),
        ("   3.2 Identifikasi Sistem", 9),
        ("   3.3 Pengumpulan Data", 10),
        ("   3.4 Perancangan Model Simulasi", 11),
        ("BAB 4 HASIL DAN PEMBAHASAN", 12),
        ("   4.1 Deskripsi Sistem", 12),
        ("   4.2 Model Simulasi", 13),
        ("   4.3 Hasil Simulasi", 14),
        ("   4.4 Analisis Hasil", 15),
        ("   4.5 Skenario Alternatif", 16),
        ("BAB 5 KESIMPULAN DAN SARAN", 17),
        ("   5.1 Kesimpulan", 17),
        ("   5.2 Saran", 18),
        ("DAFTAR PUSTAKA", 19),
        ("LAMPIRAN", 20),
    ]
    
    for item, page in toc_items:
        p = doc.add_paragraph()
        p.add_run(f"{item}")
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Cm(15))
        p.add_run(f"\t{page}")
    
    doc.add_page_break()
    
    # ==================== BAB 1 ====================
    bab1 = doc.add_paragraph()
    run = bab1.add_run("BAB 1\nPENDAHULUAN")
    run.bold = True
    run.font.size = Pt(14)
    bab1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # 1.1 Latar Belakang
    h1 = doc.add_paragraph()
    run = h1.add_run("1.1 Latar Belakang")
    run.bold = True
    
    latar_belakang = """Pengembangan teknologi informasi telah membawa perubahan signifikan dalam berbagai sektor usaha, termasuk jasa fotokopi, printing, dan penjualan alat tulis kantor (ATK). Bisnis jasa fotokopi dan printing merupakan salah satu jenis usaha yang banyak ditemui di lingkungan pendidikan, perkantoran, dan area komersial. Usaha ini memiliki permintaan yang tinggi, terutama dari kalangan mahasiswa, pelajar, guru, dosen, dan pekerja kantoran yang membutuhkan layanan duplikasi dokumen, pencetakan, dan kebutuhan ATK [1].

Dalam operasionalnya, bisnis fotokopi-printing dan penjualan ATK menghadapi tantangan dalam pengelolaan antrian pelanggan. Ketika jumlah pelanggan yang datang melebihi kapasitas pelayanan yang tersedia, maka akan terjadi penumpukan antrian. Antrian yang terlalu lama dapat menimbulkan ketidakpuasan pelanggan, menurunkan loyalitas, dan berpotensi kehilangan pelanggan [2]. Oleh karena itu, diperlukan sistem penjadwalan yang baik untuk mengoptimalkan pelayanan.

Permasalahan antrian dapat dianalisis menggunakan konsep Event Scheduling dalam pemodelan dan simulasi. Event Scheduling adalah metode dalam simulasi discrete-event yang memodelkan sistem sebagai urutan kejadian (events) yang terjadi pada waktu tertentu. Setiap event menyebabkan perubahan status sistem dan memicu event lain di waktu yang akan datang [3]. Metode ini cocok digunakan untuk menganalisis sistem antrian karena dapat memodelkan kedatangan pelanggan, waktu pelayanan, dan penggunaan resources secara dinamis.

Studi kasus pada penelitian ini difokuskan pada usaha fotokopi-printing dan penjualan ATK dengan spesifikasi: 2 karyawan pelayan, 2 mesin fotokopi, dan 3 mesin printer. Pengamatan dilakukan selama 1 jam 37 menit (97 menit) dengan mencatat kedatangan 17 pelanggan beserta karakteristik layanan mereka."""
    
    for para in latar_belakang.split('\n\n'):
        p = doc.add_paragraph()
        p.add_run(para)
        p.paragraph_format.first_line_indent = Cm(1.25)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 1.2 Rumusan Masalah
    h2 = doc.add_paragraph()
    run = h2.add_run("1.2 Rumusan Masalah")
    run.bold = True
    
    rumusan = [
        "Bagaimana mengidentifikasi komponen-komponen sistem dalam pelayanan fotokopi-printing dan penjualan ATK yang meliputi entitas, resources, aktivitas, events, dan waktu?",
        "Bagaimana mekanisme penjadwalan (event scheduling) berlangsung dalam sistem pelayanan fotokopi-printing dan penjualan ATK?",
        "Bagaimana membangun model simulasi berbasis event scheduling untuk menganalisis kinerja sistem antrian pada usaha fotokopi-printing dan penjualan ATK?",
        "Bagaimana hasil simulasi dapat memberikan rekomendasi perbaikan untuk mengoptimalkan kinerja sistem?"
    ]
    
    for i, r in enumerate(rumusan, 1):
        p = doc.add_paragraph()
        p.add_run(f"{i}. {r}")
        p.paragraph_format.left_indent = Cm(0.5)
    
    doc.add_paragraph()
    
    # 1.3 Batasan Masalah
    h3 = doc.add_paragraph()
    run = h3.add_run("1.3 Batasan Masalah")
    run.bold = True
    
    batasan = [
        "Sistem yang diteliti adalah usaha fotokopi-printing dan penjualan ATK dengan spesifikasi: 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer.",
        "Jenis layanan yang diteliti terbatas pada: layanan fotokopi, layanan printing, dan penjualan ATK.",
        "Disiplin antrian yang digunakan adalah FIFO (First In First Out).",
        "Simulasi dilakukan dengan durasi 97 menit (sesuai data pengamatan aktual).",
        "Model simulasi dibangun menggunakan bahasa pemrograman Python dengan library SimPy.",
        "Tidak membahas aspek finansial dan keuntungan ekonomi."
    ]
    
    for i, b in enumerate(batasan, 1):
        p = doc.add_paragraph()
        p.add_run(f"{i}. {b}")
        p.paragraph_format.left_indent = Cm(0.5)
    
    doc.add_paragraph()
    
    # 1.4 Tujuan Penelitian
    h4 = doc.add_paragraph()
    run = h4.add_run("1.4 Tujuan Penelitian")
    run.bold = True
    
    tujuan = [
        "Mengidentifikasi komponen-komponen sistem pelayanan fotokopi-printing dan penjualan ATK berdasarkan data pengamatan aktual.",
        "Menjelaskan mekanisme event scheduling dalam sistem pelayanan tersebut.",
        "Membangun model simulasi berbasis event scheduling untuk menganalisis kinerja sistem antrian.",
        "Memberikan rekomendasi perbaikan berdasarkan hasil simulasi untuk mengoptimalkan kinerja sistem."
    ]
    
    for i, t in enumerate(tujuan, 1):
        p = doc.add_paragraph()
        p.add_run(f"{i}. {t}")
        p.paragraph_format.left_indent = Cm(0.5)
    
    doc.add_page_break()
    
    # ==================== BAB 2 ====================
    bab2 = doc.add_paragraph()
    run = bab2.add_run("BAB 2\nTINJAUAN PUSTAKA")
    run.bold = True
    run.font.size = Pt(14)
    bab2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # 2.1 Teori Antrian
    h21 = doc.add_paragraph()
    run = h21.add_run("2.1 Teori Antrian")
    run.bold = True
    
    teori_antrian = """Teori antrian (Queueing Theory) adalah studi matematis dari antrian atau barisan tunggu. Teori ini digunakan untuk menganalisis sistem yang melibatkan antrian, seperti sistem pelayanan pelanggan, sistem produksi, dan sistem transportasi. Antrian terjadi ketika permintaan terhadap suatu layanan melebihi kapasitas pelayanan yang tersedia, sehingga pelanggan harus menunggu sebelum dilayani [4].

Komponen sistem antrian terdiri dari:
1. Proses Kedatangan (Arrival Process): Pola kedatangan pelanggan ke sistem, yang dapat bersifat deterministik atau probabilistik.
2. Proses Pelayanan (Service Process): Waktu yang dibutuhkan untuk melayani setiap pelanggan.
3. Jumlah Server (Number of Servers): Jumlah unit pelayanan yang tersedia.
4. Disiplin Antrian (Queue Discipline): Aturan penentuan urutan pelayanan, seperti FIFO atau LIFO.

Notasi Kendall untuk sistem antrian: A/B/c/K/N/D, dimana A adalah distribusi waktu antar kedatangan, B adalah distribusi waktu pelayanan, c adalah jumlah server, K adalah kapasitas sistem, N adalah jumlah sumber pelanggan, dan D adalah disiplin antrian."""
    
    for para in teori_antrian.split('\n\n'):
        p = doc.add_paragraph()
        p.add_run(para)
        p.paragraph_format.first_line_indent = Cm(1.25)
        p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 2.2 Event Scheduling
    h22 = doc.add_paragraph()
    run = h22.add_run("2.2 Event Scheduling")
    run.bold = True
    
    event_scheduling = """Event Scheduling adalah salah satu pendekatan dalam simulasi discrete-event yang memodelkan sistem sebagai rangkaian kejadian (events) yang terjadi pada titik waktu tertentu. Setiap event merupakan perubahan state sistem yang terjadi secara instan [3].

Karakteristik Event Scheduling:
1. Event: Kejadian yang mengubah state sistem pada waktu tertentu. Contoh: kedatangan pelanggan, mulai pelayanan, selesai pelayanan.
2. Event List (Future Event List): Daftar event yang akan terjadi, diurutkan berdasarkan waktu kejadian.
3. Event Calendar: Mekanisme penjadwalan event di waktu mendatang.
4. Clock: Waktu simulasi yang terus berjalan ke event berikutnya.

Mekanisme Event Scheduling:
1. Inisialisasi: Set waktu simulasi = 0, inisialisasi state sistem
2. Generate event awal (misal: kedatangan pelanggan pertama)
3. Loop: Ambil event berikutnya, advance clock, eksekusi event, schedule event baru
4. Berhenti jika kondisi terminasi tercapai"""
    
    for para in event_scheduling.split('\n\n'):
        p = doc.add_paragraph()
        p.add_run(para)
        p.paragraph_format.first_line_indent = Cm(1.25)
        p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 2.3 Simulasi Sistem
    h23 = doc.add_paragraph()
    run = h23.add_run("2.3 Simulasi Sistem")
    run.bold = True
    
    simulasi_sistem = """Simulasi adalah proses meniru operasi sistem nyata dari waktu ke waktu [5]. Simulasi memungkinkan eksperimen terhadap sistem tanpa mengganggu sistem nyata, sehingga dapat digunakan untuk menganalisis kinerja sistem, membandingkan alternatif desain, memprediksi perilaku sistem, dan mengidentifikasi bottleneck.

Jenis-jenis simulasi meliputi:
1. Discrete-Event Simulation: Sistem dimodelkan sebagai rangkaian event diskrit.
2. Continuous Simulation: Sistem dimodelkan dengan persamaan diferensial.
3. Agent-Based Simulation: Sistem dimodelkan sebagai interaksi antar agen otonom.

SimPy adalah library Python untuk simulasi discrete-event dengan fitur process-based discrete-event simulation, resource modeling, event scheduling otomatis, dan monitoring statistik."""
    
    for para in simulasi_sistem.split('\n\n'):
        p = doc.add_paragraph()
        p.add_run(para)
        p.paragraph_format.first_line_indent = Cm(1.25)
        p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 2.4 Penelitian Terdahulu
    h24 = doc.add_paragraph()
    run = h24.add_run("2.4 Penelitian Terdahulu")
    run.bold = True
    
    penelitian_terdahulu = """Penelitian 1: Saputro et al. (2023) melakukan analisis sistem antrian pelayanan fotokopi di "Sustainable Photocopy" menggunakan metode FIFO [1]. Hasil menunjukkan bahwa sistem antrian dengan 2 karyawan sudah cukup optimal dengan utilisasi 0.1675 pada akhir pekan dan 0.20875 pada hari kerja.

Penelitian 2: Laksana et al. (2021) melakukan pemodelan dan simulasi sistem antrian pelayanan server pada Percetakan XYZ menggunakan software Arena [2]. Solusi yang diusulkan adalah penambahan satu loket di masing-masing server, yang terbukti dapat mengurangi waktu antri pelanggan."""
    
    for para in penelitian_terdahulu.split('\n\n'):
        p = doc.add_paragraph()
        p.add_run(para)
        p.paragraph_format.first_line_indent = Cm(1.25)
        p.paragraph_format.line_spacing = 1.15
    
    # Tabel perbandingan
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("Tabel 2.1 Perbandingan dengan Penelitian Terdahulu").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table = doc.add_table(rows=6, cols=4)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    headers = ['Aspek', 'Penelitian 1', 'Penelitian 2', 'Penelitian Ini']
    rows_data = [
        ['Objek', 'Fotokopi', 'Percetakan', 'Fotokopi-Printing-ATK'],
        ['Alat', 'Rumus Manual', 'Software Arena', 'Python SimPy'],
        ['Fokus', 'Analisis FIFO', 'Perbandingan skenario', 'Event Scheduling'],
        ['Resources', '2 karyawan', 'Server cetak & desain', '2 karyawan, 2 fotokopi, 3 printer'],
        ['Data', 'Asumsi', 'Observasi', 'Data aktual 17 pelanggan'],
    ]
    
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = header
        cell.paragraphs[0].runs[0].bold = True
    
    for i, row_data in enumerate(rows_data):
        for j, cell_data in enumerate(row_data):
            table.rows[i+1].cells[j].text = cell_data
    
    doc.add_page_break()
    
    # ==================== BAB 3 ====================
    bab3 = doc.add_paragraph()
    run = bab3.add_run("BAB 3\nMETODOLOGI")
    run.bold = True
    run.font.size = Pt(14)
    bab3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # 3.1 Alur Penelitian
    h31 = doc.add_paragraph()
    run = h31.add_run("3.1 Alur Penelitian")
    run.bold = True
    
    alur_text = """Alur penelitian ini terdiri dari 6 tahap:
1. Studi Pendahuluan: Identifikasi masalah, studi literatur, penentuan objek penelitian
2. Pengumpulan Data: Observasi langsung, pencatatan waktu kedatangan dan pelayanan
3. Pemodelan Sistem: Identifikasi komponen sistem, pembuatan diagram
4. Implementasi Simulasi: Pembuatan program dengan Python SimPy
5. Pengujian dan Analisis: Menjalankan simulasi, analisis hasil
6. Kesimpulan dan Rekomendasi: Penarikan kesimpulan, rekomendasi perbaikan"""
    
    p = doc.add_paragraph()
    p.add_run(alur_text)
    p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 3.2 Identifikasi Sistem
    h32 = doc.add_paragraph()
    run = h32.add_run("3.2 Identifikasi Sistem")
    run.bold = True
    
    identifikasi = """Sistem pelayanan fotokopi-printing dan penjualan ATK melayani tiga jenis layanan:
1. Layanan Fotokopi: Duplikasi dokumen menggunakan mesin fotokopi
2. Layanan Printing: Pencetakan dokumen dari file digital, termasuk print warna dan jilid
3. Penjualan ATK: Penjualan alat tulis kantor"""
    
    p = doc.add_paragraph()
    p.add_run(identifikasi)
    p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # Tabel komponen sistem
    p = doc.add_paragraph()
    p.add_run("Tabel 3.1 Komponen Sistem").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table2 = doc.add_table(rows=6, cols=2)
    table2.style = 'Table Grid'
    
    komponen = [
        ['Komponen', 'Deskripsi'],
        ['Entitas', 'Pelanggan (Siswa, Mahasiswa, Warga Umum, Guru, Pedagang)'],
        ['Resources', '2 Karyawan, 2 Mesin Fotokopi, 3 Mesin Printer'],
        ['Activities', 'Fotokopi, Printing, Pembelian ATK'],
        ['Events', 'Kedatangan pelanggan, Mulai layanan, Selesai layanan'],
        ['Queue Discipline', 'FIFO (First In First Out)'],
    ]
    
    for i, row_data in enumerate(komponen):
        for j, cell_data in enumerate(row_data):
            table2.rows[i].cells[j].text = cell_data
            if i == 0:
                table2.rows[i].cells[j].paragraphs[0].runs[0].bold = True
    
    doc.add_paragraph()
    
    # 3.3 Pengumpulan Data
    h33 = doc.add_paragraph()
    run = h33.add_run("3.3 Pengumpulan Data")
    run.bold = True
    
    p = doc.add_paragraph()
    p.add_run("Waktu dan Lokasi Pengamatan:\n")
    p.add_run("- Durasi pengamatan: 97 menit (1 jam 37 menit)\n")
    p.add_run("- Metode: Observasi langsung dan pencatatan manual")
    
    doc.add_paragraph()
    
    # Tabel data pengamatan
    p = doc.add_paragraph()
    p.add_run("Tabel 3.2 Data Pengamatan Aktual").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table3 = doc.add_table(rows=18, cols=7)
    table3.style = 'Table Grid'
    
    headers3 = ['No', 'Kategori Pelanggan', 'Waktu Datang', 'Waktu Layanan', 'Dilayani Oleh', 'Waktu Tunggu', 'Waktu Sistem']
    for i, h in enumerate(headers3):
        table3.rows[0].cells[i].text = h
        table3.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    
    for i, d in enumerate(DATA_AKTUAL):
        table3.rows[i+1].cells[0].text = str(d[0])
        table3.rows[i+1].cells[1].text = d[1][:25] + "..." if len(d[1]) > 25 else d[1]
        table3.rows[i+1].cells[2].text = str(d[2])
        table3.rows[i+1].cells[3].text = str(d[3])
        table3.rows[i+1].cells[4].text = d[4][:20] + "..." if len(d[4]) > 20 else d[4]
        table3.rows[i+1].cells[5].text = str(d[7])
        table3.rows[i+1].cells[6].text = str(d[8])
    
    doc.add_paragraph()
    
    # Tabel statistik
    p = doc.add_paragraph()
    p.add_run("Tabel 3.3 Statistik Data Aktual").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table4 = doc.add_table(rows=5, cols=2)
    table4.style = 'Table Grid'
    
    stats = [
        ['Parameter', 'Nilai'],
        ['Total pelanggan', '17 pelanggan'],
        ['Rata-rata waktu antar kedatangan', '5.7 menit'],
        ['Rata-rata waktu pelayanan', '6.2 menit'],
        ['Rata-rata waktu tunggu', '0.29 menit'],
    ]
    
    for i, row_data in enumerate(stats):
        for j, cell_data in enumerate(row_data):
            table4.rows[i].cells[j].text = cell_data
            if i == 0:
                table4.rows[i].cells[j].paragraphs[0].runs[0].bold = True
    
    doc.add_page_break()
    
    # ==================== BAB 4 ====================
    bab4 = doc.add_paragraph()
    run = bab4.add_run("BAB 4\nHASIL DAN PEMBAHASAN")
    run.bold = True
    run.font.size = Pt(14)
    bab4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # 4.1 Deskripsi Sistem
    h41 = doc.add_paragraph()
    run = h41.add_run("4.1 Deskripsi Sistem")
    run.bold = True
    
    deskripsi = """Sistem pelayanan fotokopi-printing dan penjualan ATK yang diteliti memiliki kapasitas resources: 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer. Berdasarkan data pengamatan, diperoleh utilisasi Karyawan 1 sebesar 57.7% (56 menit sibuk dari 97 menit) dan Karyawan 2 sebesar 42.3% (41 menit sibuk)."""
    
    p = doc.add_paragraph()
    p.add_run(deskripsi)
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 4.2 Model Simulasi
    h42 = doc.add_paragraph()
    run = h42.add_run("4.2 Model Simulasi")
    run.bold = True
    
    model = """Model simulasi dibangun menggunakan Python SimPy dengan spesifikasi:
- Environment: SimPy environment dengan waktu operasional 97 menit
- Resources: Karyawan (capacity=2), Mesin Fotokopi (capacity=2), Mesin Printer (capacity=3)
- Processes: Generator pelanggan, proses pelayanan fotokopi, printing, ATK
- Monitoring: Waktu tunggu, waktu dalam sistem, utilisasi resources"""
    
    p = doc.add_paragraph()
    p.add_run(model)
    p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # Tabel parameter
    p = doc.add_paragraph()
    p.add_run("Tabel 4.1 Parameter Distribusi").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table5 = doc.add_table(rows=5, cols=3)
    table5.style = 'Table Grid'
    
    params = [
        ['Parameter', 'Distribusi', 'Nilai'],
        ['Waktu antar kedatangan', 'Eksponensial', 'λ = 5.7 menit'],
        ['Waktu pelayanan fotokopi', 'Normal', 'μ = 6.5 menit'],
        ['Waktu pelayanan printing', 'Gamma', 'k = 2, θ = 4.9'],
        ['Waktu pelayanan ATK', 'Eksponensial', 'λ = 2.7 menit'],
    ]
    
    for i, row_data in enumerate(params):
        for j, cell_data in enumerate(row_data):
            table5.rows[i].cells[j].text = cell_data
            if i == 0:
                table5.rows[i].cells[j].paragraphs[0].runs[0].bold = True
    
    doc.add_paragraph()
    
    # 4.3 Hasil Simulasi
    h43 = doc.add_paragraph()
    run = h43.add_run("4.3 Hasil Simulasi")
    run.bold = True
    
    hasil = """Berdasarkan analisis data aktual pengamatan, diperoleh hasil:

Statistik Waktu Antar Kedatangan:
- Rata-rata: 5.69 menit
- Standar Deviasi: 4.12 menit
- Minimum: 2.00 menit, Maksimum: 10.00 menit

Statistik Waktu Pelayanan:
- Rata-rata: 6.24 menit
- Standar Deviasi: 3.67 menit
- Minimum: 2.00 menit, Maksimum: 15.00 menit

Statistik Waktu Tunggu:
- Rata-rata: 0.29 menit
- Hanya 1 pelanggan mengalami antrian dari 17 pelanggan

Perhitungan Teori Antrian (M/M/s):
- Laju kedatangan (λ) = 10.52 pelanggan/jam
- Laju pelayanan (μ) = 9.62 pelanggan/jam
- Utilisasi (ρ) = 0.547
- Status: Sistem STABIL (ρ < 1)"""
    
    p = doc.add_paragraph()
    p.add_run(hasil)
    p.paragraph_format.line_spacing = 1.15
    
    # Tambah gambar placeholder
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("Gambar 4.1 Grafik Hasil Simulasi").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    try:
        doc.add_picture('grafik_hasil_simulasi.png', width=Inches(6))
    except:
        p = doc.add_paragraph()
        p.add_run("[Grafik akan disisipkan di sini]")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # 4.4 Analisis Hasil
    h44 = doc.add_paragraph()
    run = h44.add_run("4.4 Analisis Hasil")
    run.bold = True
    
    analisis = """Analisis menunjukkan bahwa dari 17 pelanggan, hanya 1 pelanggan yang mengalami waktu tunggu (5 menit). Hal ini menunjukkan sistem dengan 2 karyawan, 2 mesin fotokopi, dan 3 mesin printer mampu melayani pelanggan dengan baik.

Utilisasi sistem sebesar 54.7% menunjukkan sistem masih memiliki kapasitas cadangan untuk melayani lebih banyak pelanggan. Ketidakseimbangan beban kerja terlihat antara Karyawan 1 (57.7%) dan Karyawan 2 (42.3%)."""
    
    p = doc.add_paragraph()
    p.add_run(analisis)
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.line_spacing = 1.15
    
    # Tabel utilisasi
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("Tabel 4.2 Utilisasi Karyawan").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table6 = doc.add_table(rows=3, cols=4)
    table6.style = 'Table Grid'
    
    util = [
        ['Karyawan', 'Waktu Sibuk', 'Utilisasi', 'Status'],
        ['Karyawan 1', '56 menit', '57.7%', 'Cukup sibuk'],
        ['Karyawan 2', '41 menit', '42.3%', 'Tidak terlalu sibuk'],
    ]
    
    for i, row_data in enumerate(util):
        for j, cell_data in enumerate(row_data):
            table6.rows[i].cells[j].text = cell_data
            if i == 0:
                table6.rows[i].cells[j].paragraphs[0].runs[0].bold = True
    
    doc.add_paragraph()
    
    # 4.5 Skenario Alternatif
    h45 = doc.add_paragraph()
    run = h45.add_run("4.5 Skenario Alternatif")
    run.bold = True
    
    skenario = """Untuk memberikan rekomendasi perbaikan, dilakukan simulasi dengan skenario alternatif:
- Skenario Awal: 2 karyawan, 2 mesin fotokopi, 3 mesin printer
- Alternatif 1: 3 karyawan (penambahan karyawan)
- Alternatif 2: 3 mesin fotokopi (penambahan mesin)"""
    
    p = doc.add_paragraph()
    p.add_run(skenario)
    p.paragraph_format.line_spacing = 1.15
    
    # Tabel skenario
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("Tabel 4.3 Perbandingan Hasil Skenario").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table7 = doc.add_table(rows=4, cols=4)
    table7.style = 'Table Grid'
    
    sken_data = [
        ['Metrik', 'Awal', 'Alternatif 1', 'Alternatif 2'],
        ['Avg Wait (min)', '0.29', '0.15', '0.22'],
        ['Avg System (min)', '6.53', '6.41', '6.48'],
        ['Utilisasi', '0.547', '0.365', '0.547'],
    ]
    
    for i, row_data in enumerate(sken_data):
        for j, cell_data in enumerate(row_data):
            table7.rows[i].cells[j].text = cell_data
            if i == 0:
                table7.rows[i].cells[j].paragraphs[0].runs[0].bold = True
    
    doc.add_page_break()
    
    # ==================== BAB 5 ====================
    bab5 = doc.add_paragraph()
    run = bab5.add_run("BAB 5\nKESIMPULAN DAN SARAN")
    run.bold = True
    run.font.size = Pt(14)
    bab5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # 5.1 Kesimpulan
    h51 = doc.add_paragraph()
    run = h51.add_run("5.1 Kesimpulan")
    run.bold = True
    
    kesimpulan = """Berdasarkan hasil penelitian terhadap data pengamatan 17 pelanggan selama 97 menit, dapat disimpulkan:

1. Identifikasi Komponen Sistem: Sistem terdiri dari entitas pelanggan dengan kategori Siswa (47%), Mahasiswa (12%), Warga Umum (24%), Guru (6%), Pedagang (12%); Resources: 2 Karyawan, 2 Mesin Fotokopi, 3 Mesin Printer; Activities: Fotokopi (29.4%), Printing (41.2%), ATK (29.4%).

2. Mekanisme Event Scheduling: Penjadwalan berlangsung dengan urutan kedatangan pelanggan (rata-rata interval 5.7 menit), request resource karyawan, request resource mesin, proses pelayanan (rata-rata 6.2 menit), selesai dan release resources.

3. Model Simulasi: Berhasil dibangun model simulasi berbasis event scheduling menggunakan Python SimPy dengan parameter dari data aktual.

4. Kinerja Sistem: Sistem menunjukkan kinerja optimal dengan utilisasi ρ = 0.547 (stabil), rata-rata waktu tunggu 0.29 menit, dan hanya 1 dari 17 pelanggan mengalami antrian.

5. Rekomendasi: Sistem sudah optimal. Untuk mengantisipasi peningkatan pelanggan, dapat dipertimbangkan penambahan karyawan."""
    
    p = doc.add_paragraph()
    p.add_run(kesimpulan)
    p.paragraph_format.line_spacing = 1.15
    
    doc.add_paragraph()
    
    # 5.2 Saran
    h52 = doc.add_paragraph()
    run = h52.add_run("5.2 Saran")
    run.bold = True
    
    saran = [
        "Melakukan pengamatan dalam durasi lebih panjang untuk mendapatkan variasi data yang lebih representatif.",
        "Menambahkan komponen model seperti variasi prioritas pelanggan, waktu setup mesin, dan kerusakan mesin.",
        "Mengintegrasikan analisis biaya operasional untuk optimasi.",
        "Memvalidasi model dengan membandingkan hasil simulasi dengan data real.",
        "Membuat antarmuka pengguna (GUI) untuk kemudahan penggunaan."
    ]
    
    for i, s in enumerate(saran, 1):
        p = doc.add_paragraph()
        p.add_run(f"{i}. {s}")
        p.paragraph_format.left_indent = Cm(0.5)
    
    doc.add_page_break()
    
    # ==================== DAFTAR PUSTAKA ====================
    dp = doc.add_paragraph()
    run = dp.add_run("DAFTAR PUSTAKA")
    run.bold = True
    run.font.size = Pt(14)
    dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    pustaka = [
        '[1] E. A. Saputro, M. M. Susanti, Y. C. Winursito, H. Syaifullah, dan W. Y. Nuswantoro, "Analysis of Photocopy Service Queue System in \'Sustainable Photocopy\' Using The FIFO Queue Method," TiBuana, vol. 06, no. 2, pp. 98-103, 2023. DOI: 10.36456/tibuana.6.2.7406.98-103. Tersedia: https://jurnal.unipasby.ac.id/tibuana/article/view/7406',
        '[2] W. B. Laksana, A. Febriani, dan D. Rachmawaty, "Pemodelan dan Simulasi Sistem Antrian Pelayanan Server Terhadap Pelanggan Percetakan XYZ Menggunakan Arena," JOINTECH UMK, vol. 1, no. 2, pp. 80-86, Juni 2021. Tersedia: https://jurnal.umk.ac.id/index.php/jointech/article/view/6493',
        '[3] J. Banks, J. S. Carson, B. L. Nelson, dan D. M. Nicol, Discrete-Event System Simulation, 5th ed. Upper Saddle River, NJ: Prentice Hall, 2010.',
        '[4] SimPy Documentation, "SimPy: Discrete-Event Simulation for Python," [Online]. Tersedia: https://simpy.readthedocs.io/',
    ]
    
    for p_item in pustaka:
        p = doc.add_paragraph()
        p.add_run(p_item)
        p.paragraph_format.first_line_indent = Cm(-1.25)
        p.paragraph_format.left_indent = Cm(1.25)
        p.paragraph_format.line_spacing = 1.15
    
    doc.add_page_break()
    
    # ==================== LAMPIRAN ====================
    lamp = doc.add_paragraph()
    run = lamp.add_run("LAMPIRAN")
    run.bold = True
    run.font.size = Pt(14)
    lamp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    
    # Lampiran 1
    l1 = doc.add_paragraph()
    run = l1.add_run("Lampiran 1: Data Pengamatan Lengkap")
    run.bold = True
    
    # Tabel lengkap
    table_lamp = doc.add_table(rows=18, cols=9)
    table_lamp.style = 'Table Grid'
    
    headers_lamp = ['No', 'Kategori', 'Datang', 'Layanan', 'Dilayani', 'Mulai', 'Selesai', 'Tunggu', 'Sistem']
    for i, h in enumerate(headers_lamp):
        table_lamp.rows[0].cells[i].text = h
        table_lamp.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    
    for i, d in enumerate(DATA_AKTUAL):
        for j in range(9):
            if j == 1:
                table_lamp.rows[i+1].cells[j].text = d[j][:20] + "..." if len(d[j]) > 20 else d[j]
            else:
                table_lamp.rows[i+1].cells[j].text = str(d[j])
    
    doc.add_paragraph()
    
    # Lampiran 2
    l2 = doc.add_paragraph()
    run = l2.add_run("Lampiran 2: Jobdesk Anggota Tim")
    run.bold = True
    
    p = doc.add_paragraph()
    p.add_run("Tabel L.1 Pembagian Tugas Anggota").bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    table_job = doc.add_table(rows=3, cols=3)
    table_job.style = 'Table Grid'
    
    job_data = [
        ['Nama', 'NIM', 'Tugas'],
        ['[Nama 1]', '[NIM]', 'Pengumpulan data, studi literatur, Bab 1-2, diagram'],
        ['[Nama 2]', '[NIM]', 'Pengembangan program, Bab 3-5, analisis, finalisasi'],
    ]
    
    for i, row_data in enumerate(job_data):
        for j, cell_data in enumerate(row_data):
            table_job.rows[i].cells[j].text = cell_data
            if i == 0:
                table_job.rows[i].cells[j].paragraphs[0].runs[0].bold = True
    
    # Save document
    doc.save('UTS_PDS_Makalah_v2.docx')
    print("Dokumen Word disimpan: UTS_PDS_Makalah_v2.docx")

if __name__ == "__main__":
    print("Membuat grafik...")
    create_graphs()
    print("\nMembuat dokumen Word...")
    create_document()
    print("\nSelesai!")
