# ============================================================================
# MODEL SIMULASI SISTEM ANTRIAN FOTOKOPI-PRINTING & PENJUALAN ATK
# Menggunakan Metode Event Scheduling dengan Python (SimPy)
# ============================================================================
# Jalankan di Google Colab atau Python lokal
# Untuk Colab: !pip install simpy pandas numpy matplotlib
# ============================================================================

import simpy
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from collections import defaultdict
import random
from datetime import datetime

# ============================================================================
# BAGIAN 1: DATA AKTUAL DARI PENGAMATAN
# ============================================================================
print("=" * 70)
print("BAGIAN 1: DATA PENGAMATAN AKTUAL")
print("=" * 70)
print()

# Data 17 pelanggan dari pengamatan langsung
DATA_AKTUAL = [
    # (No, Kategori, Waktu Datang, Waktu Layanan, Dilayani Oleh, Mulai, Selesai, Waktu Tunggu, Waktu Sistem)
    (1, "Warga Umum (Fotokopi KTP/KK)", 0, 8, "Karyawan 1 (Fotokopi)", 0, 8, 0, 8),
    (2, "Siswa (Beli Buku Tulis & Pulpen)", 4, 3, "Karyawan 2 (ATK)", 4, 7, 0, 3),
    (3, "Siswa (Print & Jilid Makalah)", 9, 9, "Karyawan 1 (Printer)", 9, 18, 0, 9),
    (4, "Pedagang (Beli Nota & Lakban)", 13, 2, "Karyawan 2 (ATK)", 13, 15, 0, 2),
    (5, "Siswa (Beli Karton & Spidol)", 18, 3, "Karyawan 2 (ATK)", 18, 21, 0, 3),
    (6, "Warga Umum (Fotokopi Dokumen)", 28, 6, "Karyawan 1 (Fotokopi)", 28, 34, 0, 6),
    (7, "Siswa (Print Tugas Warna)", 32, 10, "Karyawan 2 (Printer)", 32, 42, 0, 10),
    (8, "Siswa (Beli Pensil & Penggaris)", 37, 2, "Karyawan 1 (ATK)", 37, 39, 0, 2),
    (9, "Siswa (Print Tugas Sekolah)", 47, 7, "Karyawan 1 (Printer)", 47, 54, 0, 7),
    (10, "Siswa (Beli Map & Sampul)", 55, 4, "Karyawan 2 (ATK)", 55, 59, 0, 4),
    (11, "Mahasiswa (Print Skripsi)", 60, 15, "Karyawan 1 (Printer)", 60, 75, 0, 15),
    (12, "Warga Umum (Fotokopi Ijazah)", 65, 5, "Karyawan 2 (Fotokopi)", 65, 70, 0, 5),
    (13, "Siswa (Beli Kertas HVS)", 70, 3, "Karyawan 1 (ATK)", 75, 78, 5, 8),
    (14, "Guru (Print & Fotokopi Soal)", 72, 12, "Karyawan 2 (Printer)", 72, 84, 0, 12),
    (15, "Siswa (Print Tugas Berwarna)", 80, 8, "Karyawan 1 (Printer)", 80, 88, 0, 8),
    (16, "Mahasiswa (Beli Amplop)", 85, 2, "Karyawan 2 (ATK)", 85, 87, 0, 2),
    (17, "Warga Umum (Fotokopi KK)", 90, 7, "Karyawan 1 (Fotokopi)", 90, 97, 0, 7),
]

# Tampilkan data dalam bentuk tabel
print("Tabel 1. Data Pengamatan 17 Pelanggan")
print("-" * 70)

# Buat DataFrame untuk tampilan yang lebih baik
df_data = pd.DataFrame(DATA_AKTUAL, columns=[
    'No', 'Kategori Pelanggan', 'Waktu Datang', 'Waktu Layanan', 
    'Dilayani Oleh', 'Mulai', 'Selesai', 'Waktu Tunggu', 'Waktu Sistem'
])

# Tampilkan subset kolom penting
print(df_data[['No', 'Kategori Pelanggan', 'Waktu Datang', 'Waktu Layanan', 'Waktu Tunggu']].to_string(index=False))
print()

# ============================================================================
# BAGIAN 2: ANALISIS STATISTIK DATA AKTUAL
# ============================================================================
print("=" * 70)
print("BAGIAN 2: ANALISIS STATISTIK DATA AKTUAL")
print("=" * 70)
print()

# Hitung waktu antar kedatangan
waktu_antar_kedatangan = []
for i in range(1, len(DATA_AKTUAL)):
    interval = DATA_AKTUAL[i][2] - DATA_AKTUAL[i-1][2]
    waktu_antar_kedatangan.append(interval)

print(">>> ANALISIS WAKTU ANTAR KEDATANGAN <<<")
print(f"    Data interval: {waktu_antar_kedatangan}")
print(f"    Rata-rata     : {np.mean(waktu_antar_kedatangan):.2f} menit")
print(f"    Std Deviasi   : {np.std(waktu_antar_kedatangan):.2f} menit")
print(f"    Minimum       : {min(waktu_antar_kedatangan):.2f} menit")
print(f"    Maksimum      : {max(waktu_antar_kedatangan):.2f} menit")
print()

# Hitung statistik waktu pelayanan
waktu_layanan = [d[3] for d in DATA_AKTUAL]

print(">>> ANALISIS WAKTU PELAYANAN <<<")
print(f"    Data          : {waktu_layanan}")
print(f"    Rata-rata     : {np.mean(waktu_layanan):.2f} menit")
print(f"    Std Deviasi   : {np.std(waktu_layanan):.2f} menit")
print(f"    Minimum       : {min(waktu_layanan):.2f} menit")
print(f"    Maksimum      : {max(waktu_layanan):.2f} menit")
print()

# Hitung statistik waktu tunggu
waktu_tunggu = [d[7] for d in DATA_AKTUAL]
waktu_sistem = [d[8] for d in DATA_AKTUAL]

print(">>> ANALISIS WAKTU TUNGGU <<<")
print(f"    Data          : {waktu_tunggu}")
print(f"    Rata-rata     : {np.mean(waktu_tunggu):.2f} menit")
print(f"    Pelanggan menunggu: {sum(1 for w in waktu_tunggu if w > 0)} dari {len(waktu_tunggu)} pelanggan")
print()

print(">>> ANALISIS WAKTU DALAM SISTEM <<<")
print(f"    Data          : {waktu_sistem}")
print(f"    Rata-rata     : {np.mean(waktu_sistem):.2f} menit")
print()

# Hitung distribusi jenis layanan
print(">>> DISTRIBUSI JENIS LAYANAN <<<")
fotokopi_count = sum(1 for d in DATA_AKTUAL if 'Fotokopi' in d[1])
printing_count = sum(1 for d in DATA_AKTUAL if 'Print' in d[1])
atk_count = sum(1 for d in DATA_AKTUAL if 'Beli' in d[1])
total = len(DATA_AKTUAL)

print(f"    Fotokopi      : {fotokopi_count} pelanggan ({fotokopi_count/total*100:.1f}%)")
print(f"    Printing      : {printing_count} pelanggan ({printing_count/total*100:.1f}%)")
print(f"    ATK           : {atk_count} pelanggan ({atk_count/total*100:.1f}%)")
print()

# Hitung distribusi kategori pelanggan
print(">>> DISTRIBUSI KATEGORI PELANGGAN <<<")
siswa = sum(1 for d in DATA_AKTUAL if 'Siswa' in d[1])
mahasiswa = sum(1 for d in DATA_AKTUAL if 'Mahasiswa' in d[1])
warga = sum(1 for d in DATA_AKTUAL if 'Warga' in d[1])
guru = sum(1 for d in DATA_AKTUAL if 'Guru' in d[1])
pedagang = sum(1 for d in DATA_AKTUAL if 'Pedagang' in d[1])

print(f"    Siswa         : {siswa} pelanggan ({siswa/total*100:.1f}%)")
print(f"    Mahasiswa     : {mahasiswa} pelanggan ({mahasiswa/total*100:.1f}%)")
print(f"    Warga Umum    : {warga} pelanggan ({warga/total*100:.1f}%)")
print(f"    Guru          : {guru} pelanggan ({guru/total*100:.1f}%)")
print(f"    Pedagang      : {pedagang} pelanggan ({pedagang/total*100:.1f}%)")
print()

# Hitung utilisasi karyawan
print(">>> UTILISASI KARYAWAN <<<")
waktu_sibuk_k1 = sum(d[3] for d in DATA_AKTUAL if 'Karyawan 1' in d[4])
waktu_sibuk_k2 = sum(d[3] for d in DATA_AKTUAL if 'Karyawan 2' in d[4])
total_waktu = 97  # menit

print(f"    Karyawan 1    : {waktu_sibuk_k1} menit sibuk dari {total_waktu} menit")
print(f"                   Utilisasi = {waktu_sibuk_k1/total_waktu*100:.1f}%")
print(f"    Karyawan 2    : {waktu_sibuk_k2} menit sibuk dari {total_waktu} menit")
print(f"                   Utilisasi = {waktu_sibuk_k2/total_waktu*100:.1f}%")
print()

# ============================================================================
# BAGIAN 3: PERHITUNGAN TEORI ANTRIAN M/M/s
# ============================================================================
print("=" * 70)
print("BAGIAN 3: PERHITUNGAN TEORI ANTRIAN (M/M/s)")
print("=" * 70)
print()

# Parameter dari data aktual
lambda_rate = 60 / np.mean(waktu_antar_kedatangan)  # pelanggan/jam
mu_rate = 60 / np.mean(waktu_layanan)  # pelanggan/jam
s = 2  # jumlah karyawan

print(">>> PARAMETER SISTEM <<<")
print(f"    λ (laju kedatangan)  : {lambda_rate:.2f} pelanggan/jam")
print(f"    μ (laju pelayanan)   : {mu_rate:.2f} pelanggan/jam")
print(f"    s (jumlah server)    : {s} karyawan")
print()

# Hitung utilisasi
rho = lambda_rate / (s * mu_rate)
print(">>> PERHITUNGAN UTILISASI <<<")
print(f"    ρ = λ / (s × μ)")
print(f"    ρ = {lambda_rate:.2f} / ({s} × {mu_rate:.2f})")
print(f"    ρ = {rho:.4f}")
print()

if rho < 1:
    print(f"    STATUS: SISTEM STABIL (ρ = {rho:.4f} < 1)")
    print("    Antrian tidak akan tumbuh tak terbatas")
else:
    print(f"    STATUS: SISTEM TIDAK STABIL (ρ = {rho:.4f} >= 1)")
    print("    Antrian akan tumbuh terus menerus")
print()

# Hitung P0 (probabilitas sistem kosong)
import math
sum_p0 = 1
for n in range(1, s):
    sum_p0 += (lambda_rate/mu_rate)**n / math.factorial(n)
sum_p0 += (lambda_rate/mu_rate)**s / (math.factorial(s) * (1 - rho))
P0 = 1 / sum_p0

print(">>> PROBABILITAS SISTEM KOSONG (P₀) <<<")
print(f"    P₀ = 1 / Σ (λ/μ)ⁿ/n! ... = {P0:.4f}")
print(f"    Artinya: {P0*100:.2f}% waktu sistem tidak ada pelanggan")
print()

# Hitung Lq (rata-rata jumlah dalam antrian)
Lq = (P0 * (lambda_rate/mu_rate)**s * rho) / (math.factorial(s) * (1-rho)**2)
print(">>> RATA-RATA JUMLAH DALAM ANTRIAN (Lq) <<<")
print(f"    Lq = {Lq:.4f} pelanggan")
print()

# Hitung Wq (rata-rata waktu dalam antrian)
Wq = Lq / lambda_rate
print(">>> RATA-RATA WAKTU DALAM ANTRIAN (Wq) <<<")
print(f"    Wq = Lq / λ = {Lq:.4f} / {lambda_rate:.2f} = {Wq:.4f} jam")
print(f"    Wq = {Wq*60:.2f} menit")
print()

# Hitung L (rata-rata jumlah dalam sistem)
L = Lq + lambda_rate/mu_rate
print(">>> RATA-RATA JUMLAH DALAM SISTEM (L) <<<")
print(f"    L = Lq + λ/μ = {Lq:.4f} + {lambda_rate/mu_rate:.4f} = {L:.4f} pelanggan")
print()

# Hitung W (rata-rata waktu dalam sistem)
W = Wq + 1/mu_rate
print(">>> RATA-RATA WAKTU DALAM SISTEM (W) <<<")
print(f"    W = Wq + 1/μ = {Wq:.4f} + {1/mu_rate:.4f} = {W:.4f} jam")
print(f"    W = {W*60:.2f} menit")
print()

# ============================================================================
# BAGIAN 4: KONFIGURASI MODEL SIMULASI
# ============================================================================
print("=" * 70)
print("BAGIAN 4: KONFIGURASI MODEL SIMULASI")
print("=" * 70)
print()

class KonfigurasiSistem:
    """Menyimpan parameter konfigurasi sistem"""
    
    # Resources
    JUMLAH_KARYAWAN = 2
    JUMLAH_MESIN_FOTOKOPI = 2
    JUMLAH_MESIN_PRINTER = 3
    
    # Waktu operasional
    WAKTU_OPERASIONAL = 97  # menit
    
    # Parameter dari data aktual
    RATA_RATA_KEDATANGAN = np.mean(waktu_antar_kedatangan)  # 5.7 menit
    RATA_RATA_PELAYANAN = np.mean(waktu_layanan)  # 6.2 menit
    
    # Waktu pelayanan per jenis
    # Fotokopi: data pelanggan 1,6,12,17
    RATA_RATA_FOTOKOPI = 6.5
    # Printing: data pelanggan 3,7,9,11,14,15
    RATA_RATA_PRINTING = 9.8
    # ATK: data pelanggan 2,4,5,8,10,13,16
    RATA_RATA_ATK = 2.7
    
    # Probabilitas jenis layanan
    PROB_FOTOKOPI = fotokopi_count / total  # 0.29
    PROB_PRINTING = printing_count / total  # 0.41
    PROB_ATK = atk_count / total  # 0.29

config = KonfigurasiSistem()

print(">>> PARAMETER KONFIGURASI <<<")
print(f"    Jumlah Karyawan     : {config.JUMLAH_KARYAWAN}")
print(f"    Jumlah Mesin Fotokopi: {config.JUMLAH_MESIN_FOTOKOPI}")
print(f"    Jumlah Mesin Printer : {config.JUMLAH_MESIN_PRINTER}")
print(f"    Waktu Operasional    : {config.WAKTU_OPERASIONAL} menit")
print()
print(f"    Rata-rata Kedatangan : {config.RATA_RATA_KEDATANGAN:.2f} menit")
print(f"    Rata-rata Pelayanan  : {config.RATA_RATA_PELAYANAN:.2f} menit")
print()
print(f"    Prob. Fotokopi       : {config.PROB_FOTOKOPI*100:.1f}%")
print(f"    Prob. Printing       : {config.PROB_PRINTING*100:.1f}%")
print(f"    Prob. ATK            : {config.PROB_ATK*100:.1f}%")
print()

# ============================================================================
# BAGIAN 5: KELAS SIMULASI
# ============================================================================
print("=" * 70)
print("BAGIAN 5: MENJALANKAN SIMULASI EVENT SCHEDULING")
print("=" * 70)
print()

class StatistikSimulasi:
    """Mencatat statistik selama simulasi"""
    def __init__(self):
        self.waktu_tunggu = []
        self.waktu_sistem = []
        self.pelanggan_terlayani = 0
        self.pelanggan_per_jenis = defaultdict(int)
        self.event_log = []
        self.antrian_per_waktu = []
        
    def log_event(self, waktu, event, detail):
        """Mencatat setiap event"""
        self.event_log.append({
            'waktu': waktu,
            'event': event,
            'detail': detail
        })

class Pelanggan:
    """Representasi pelanggan"""
    def __init__(self, id, waktu_datang, jenis_layanan):
        self.id = id
        self.waktu_datang = waktu_datang
        self.jenis_layanan = jenis_layanan
        self.waktu_mulai = None
        self.waktu_selesai = None
        
    def __str__(self):
        return f"P{self.id:02d}-{self.jenis_layanan[:4].upper()}"

def jalankan_simulasi(config, seed=42):
    """Menjalankan simulasi dengan SimPy"""
    
    # Set seed untuk reproducibility
    random.seed(seed)
    np.random.seed(seed)
    
    # Inisialisasi
    env = simpy.Environment()
    statistik = StatistikSimulasi()
    
    # Buat resources
    karyawan = simpy.Resource(env, capacity=config.JUMLAH_KARYAWAN)
    mesin_fotokopi = simpy.Resource(env, capacity=config.JUMLAH_MESIN_FOTOKOPI)
    mesin_printer = simpy.Resource(env, capacity=config.JUMLAH_MESIN_PRINTER)
    
    id_counter = [0]  # pakai list agar bisa di-modify di nested function
    
    def generator_pelanggan(env, statistik):
        """Membuat pelanggan dengan distribusi eksponensial"""
        while True:
            # Generate waktu antar kedatangan
            interval = random.expovariate(1/config.RATA_RATA_KEDATANGAN)
            yield env.timeout(interval)
            
            # Buat pelanggan baru
            id_counter[0] += 1
            id_pel = id_counter[0]
            
            # Tentukan jenis layanan
            rand = random.random()
            if rand < config.PROB_FOTOKOPI:
                jenis = "Fotokopi"
            elif rand < config.PROB_FOTOKOPI + config.PROB_PRINTING:
                jenis = "Printing"
            else:
                jenis = "ATK"
            
            pelanggan = Pelanggan(id_pel, env.now, jenis)
            statistik.pelanggan_per_jenis[jenis] += 1
            
            # EVENT: Kedatangan
            statistik.log_event(env.now, "KEDATANGAN", str(pelanggan))
            print(f"[{env.now:6.2f} menit] KEDATANGAN  : {pelanggan} tiba di sistem")
            
            # Mulai proses pelayanan
            env.process(proses_pelayanan(env, pelanggan, statistik, karyawan, mesin_fotokopi, mesin_printer))
    
    def proses_pelayanan(env, pelanggan, statistik, karyawan, mesin_fotokopi, mesin_printer):
        """Proses pelayanan pelanggan"""
        waktu_mulai_antri = env.now
        
        # Request karyawan
        with karyawan.request() as req:
            yield req
            
            waktu_mulai_layanan = env.now
            pelanggan.waktu_mulai = waktu_mulai_layanan
            waktu_tunggu = waktu_mulai_layanan - waktu_mulai_antri
            
            statistik.waktu_tunggu.append(waktu_tunggu)
            
            # EVENT: Mulai Layanan
            statistik.log_event(env.now, "MULAI LAYANAN", f"{pelanggan}, tunggu={waktu_tunggu:.2f}m")
            
            if waktu_tunggu > 0:
                print(f"[{env.now:6.2f} menit] MULAI       : {pelanggan} dilayani (tunggu {waktu_tunggu:.2f} menit)")
            else:
                print(f"[{env.now:6.2f} menit] MULAI       : {pelanggan} dilayani langsung")
            
            # Proses sesuai jenis layanan
            if pelanggan.jenis_layanan == "Fotokopi":
                with mesin_fotokopi.request() as req_foto:
                    yield req_foto
                    waktu_pelayanan = max(1, random.gauss(config.RATA_RATA_FOTOKOPI, 1.5))
                    print(f"[{env.now:6.2f} menit] PROSES      : {pelanggan} menggunakan mesin fotokopi ({waktu_pelayanan:.1f} menit)")
                    yield env.timeout(waktu_pelayanan)
                    
            elif pelanggan.jenis_layanan == "Printing":
                with mesin_printer.request() as req_print:
                    yield req_print
                    waktu_pelayanan = max(1, random.gammavariate(2, config.RATA_RATA_PRINTING/2))
                    print(f"[{env.now:6.2f} menit] PROSES      : {pelanggan} menggunakan printer ({waktu_pelayanan:.1f} menit)")
                    yield env.timeout(waktu_pelayanan)
                    
            else:  # ATK
                waktu_pelayanan = max(1, random.expovariate(1/config.RATA_RATA_ATK))
                print(f"[{env.now:6.2f} menit] PROSES      : {pelanggan} membeli ATK ({waktu_pelayanan:.1f} menit)")
                yield env.timeout(waktu_pelayanan)
        
        # EVENT: Selesai
        pelanggan.waktu_selesai = env.now
        waktu_sistem = env.now - pelanggan.waktu_datang
        statistik.waktu_sistem.append(waktu_sistem)
        statistik.pelanggan_terlayani += 1
        
        statistik.log_event(env.now, "SELESAI", f"{pelanggan}, sistem={waktu_sistem:.2f}m")
        print(f"[{env.now:6.2f} menit] SELESAI     : {pelanggan} keluar (total {waktu_sistem:.2f} menit)")
    
    # Jalankan simulasi
    print(">>> MEMULAI SIMULASI <<<")
    print("-" * 70)
    
    env.process(generator_pelanggan(env, statistik))
    env.run(until=config.WAKTU_OPERASIONAL)
    
    print("-" * 70)
    print(">>> SIMULASI SELESAI <<<")
    print()
    
    return statistik

# Jalankan simulasi
statistik = jalankan_simulasi(config, seed=42)

# ============================================================================
# BAGIAN 6: HASIL SIMULASI
# ============================================================================
print("=" * 70)
print("BAGIAN 6: HASIL SIMULASI")
print("=" * 70)
print()

print(">>> RINGKASAN HASIL <<<")
print(f"    Total pelanggan terlayani : {statistik.pelanggan_terlayani}")
print()

if statistik.waktu_tunggu:
    print(">>> STATISTIK WAKTU TUNGGU <<<")
    print(f"    Data    : {[round(w, 2) for w in statistik.waktu_tunggu]}")
    print(f"    Rata-rata: {np.mean(statistik.waktu_tunggu):.2f} menit")
    print(f"    Minimum  : {min(statistik.waktu_tunggu):.2f} menit")
    print(f"    Maksimum : {max(statistik.waktu_tunggu):.2f} menit")
    menunggu = sum(1 for w in statistik.waktu_tunggu if w > 0)
    print(f"    Pelanggan menunggu: {menunggu} dari {len(statistik.waktu_tunggu)}")
    print()

if statistik.waktu_sistem:
    print(">>> STATISTIK WAKTU DALAM SISTEM <<<")
    print(f"    Data    : {[round(w, 2) for w in statistik.waktu_sistem]}")
    print(f"    Rata-rata: {np.mean(statistik.waktu_sistem):.2f} menit")
    print(f"    Minimum  : {min(statistik.waktu_sistem):.2f} menit")
    print(f"    Maksimum : {max(statistik.waktu_sistem):.2f} menit")
    print()

print(">>> DISTRIBUSI PELANGGAN PER JENIS LAYANAN <<<")
for jenis, jumlah in statistik.pelanggan_per_jenis.items():
    persen = jumlah / statistik.pelanggan_terlayani * 100
    print(f"    {jenis:12}: {jumlah} pelanggan ({persen:.1f}%)")
print()

# ============================================================================
# BAGIAN 7: PERBANDINGAN DATA AKTUAL VS SIMULASI
# ============================================================================
print("=" * 70)
print("BAGIAN 7: PERBANDINGAN DATA AKTUAL VS SIMULASI")
print("=" * 70)
print()

print("┌─────────────────────────┬──────────────┬──────────────┐")
print("│         Metrik          │ Data Aktual  │   Simulasi   │")
print("├─────────────────────────┼──────────────┼──────────────┤")
print(f"│ Total Pelanggan         │ {len(DATA_AKTUAL):>12} │ {statistik.pelanggan_terlayani:>12} │")
print(f"│ Rata-rata Waktu Tunggu  │ {np.mean(waktu_tunggu):>10.2f} m │ {np.mean(statistik.waktu_tunggu):>10.2f} m │")
print(f"│ Rata-rata Waktu Sistem  │ {np.mean(waktu_sistem):>10.2f} m │ {np.mean(statistik.waktu_sistem):>10.2f} m │")
print(f"│ Utilisasi (ρ)           │ {rho:>12.4f} │ {rho:>12.4f} │")
print("└─────────────────────────┴──────────────┴──────────────┘")
print()

# ============================================================================
# BAGIAN 8: VISUALISASI
# ============================================================================
print("=" * 70)
print("BAGIAN 8: MEMBUAT VISUALISASI GRAFIK")
print("=" * 70)
print()

# Buat grafik
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1: Waktu Layanan per Pelanggan (Data Aktual)
ax1 = axes[0, 0]
ax1.bar(range(1, 18), waktu_layanan, color='steelblue', edgecolor='black')
ax1.axhline(np.mean(waktu_layanan), color='red', linestyle='--', 
           label=f'Rata-rata: {np.mean(waktu_layanan):.2f} menit')
ax1.set_xlabel('Nomor Pelanggan', fontsize=11)
ax1.set_ylabel('Waktu Layanan (menit)', fontsize=11)
ax1.set_title('Waktu Layanan Setiap Pelanggan (Data Aktual)', fontsize=12)
ax1.legend()
ax1.grid(True, alpha=0.3)

# Plot 2: Distribusi Jenis Layanan
ax2 = axes[0, 1]
labels = ['Fotokopi', 'Printing', 'ATK']
sizes = [fotokopi_count, printing_count, atk_count]
colors = ['#3498db', '#2ecc71', '#f39c12']
explode = (0.05, 0.05, 0.05)
ax2.pie(sizes, explode=explode, labels=labels, autopct='%1.1f%%', 
        colors=colors, startangle=90, shadow=True, textprops={'fontsize': 12})
ax2.set_title('Distribusi Jenis Layanan', fontsize=12)

# Plot 3: Distribusi Kategori Pelanggan
ax3 = axes[1, 0]
kategori = ['Siswa', 'Mahasiswa', 'Warga\nUmum', 'Guru', 'Pedagang']
jumlah_kat = [siswa, mahasiswa, warga, guru, pedagang]
colors_kat = ['#e74c3c', '#9b59b6', '#1abc9c', '#34495e', '#f1c40f']
bars = ax3.bar(kategori, jumlah_kat, color=colors_kat, edgecolor='black')
ax3.set_xlabel('Kategori Pelanggan', fontsize=11)
ax3.set_ylabel('Jumlah', fontsize=11)
ax3.set_title('Distribusi Kategori Pelanggan', fontsize=12)
ax3.grid(True, alpha=0.3, axis='y')
for bar, val in zip(bars, jumlah_kat):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
            str(val), ha='center', va='bottom', fontsize=11, fontweight='bold')

# Plot 4: Utilisasi Karyawan
ax4 = axes[1, 1]
karyawan_labels = ['Karyawan 1', 'Karyawan 2']
utilisasi_values = [waktu_sibuk_k1/total_waktu*100, waktu_sibuk_k2/total_waktu*100]
bars4 = ax4.bar(karyawan_labels, utilisasi_values, color=['#3498db', '#2ecc71'], 
                edgecolor='black', width=0.5)
ax4.set_ylabel('Utilisasi (%)', fontsize=11)
ax4.set_title('Utilisasi Karyawan', fontsize=12)
ax4.set_ylim(0, 100)
ax4.grid(True, alpha=0.3, axis='y')
for bar, val in zip(bars4, utilisasi_values):
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f'{val:.1f}%', ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('grafik_hasil_simulasi.png', dpi=150, bbox_inches='tight')
plt.show()

print(">>> Grafik disimpan: grafik_hasil_simulasi.png")
print()

# ============================================================================
# BAGIAN 9: KESIMPULAN
# ============================================================================
print("=" * 70)
print("BAGIAN 9: KESIMPULAN")
print("=" * 70)
print()

print(">>> KESIMPULAN ANALISIS <<<")
print()
print(f"1. SISTEM ANTRIAN")
print(f"   - Model: M/M/{config.JUMLAH_KARYAWAN} (Multi-Channel Single Phase)")
print(f"   - Status: STABIL (ρ = {rho:.4f} < 1)")
print()
print(f"2. KINERJA SISTEM")
print(f"   - Rata-rata waktu tunggu: {np.mean(waktu_tunggu):.2f} menit")
print(f"   - Hanya {sum(1 for w in waktu_tunggu if w > 0)} dari {len(waktu_tunggu)} pelanggan mengalami antrian")
print(f"   - Utilisasi rata-rata: {(waktu_sibuk_k1 + waktu_sibuk_k2)/(2*total_waktu)*100:.1f}%")
print()
print(f"3. REKOMENDASI")
print(f"   - Sistem sudah optimal untuk kondisi saat ini")
print(f"   - Masih ada kapasitas cadangan untuk peningkatan pelanggan")
print(f"   - Perlu pemerataan beban kerja antar karyawan")
print()
print("=" * 70)
print("PROGRAM SIMULASI SELESAI")
print("=" * 70)
