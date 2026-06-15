import pandas as pd
import os

# ============================================================
# FINAL PROJECT - DATA VISUALIZATION
# Kemiskinan & IPM Indonesia
# Data Preparation Script
# ============================================================

# Path otomatis ke folder yang sama dengan script ini
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# -----------------------------------------------------------
# 1. LOAD DATASET
# -----------------------------------------------------------
df = pd.read_csv(os.path.join(BASE_DIR, 'Klasifikasi Tingkat Kemiskinan di Indonesia.csv'))
print(f"Dataset loaded: {df.shape[0]} baris, {df.shape[1]} kolom")
print(f"Missing values: {df.isnull().sum().sum()}")

# -----------------------------------------------------------
# 2. RENAME KOLOM
# -----------------------------------------------------------
df.rename(columns={
    'Provinsi'                                                                    : 'Provinsi',
    'Kab/Kota'                                                                    : 'Kab_Kota',
    'Persentase Penduduk Miskin (P0) Menurut Kabupaten/Kota (Persen)'             : 'P0_Kemiskinan',
    'Rata-rata Lama Sekolah Penduduk 15+ (Tahun)'                                 : 'RLS_Sekolah',
    'Pengeluaran per Kapita Disesuaikan (Ribu Rupiah/Orang/Tahun)'                : 'Pengeluaran_Kapita',
    'Indeks Pembangunan Manusia'                                                   : 'IPM',
    'Umur Harapan Hidup (Tahun)'                                                  : 'UHH',
    'Persentase rumah tangga yang memiliki akses terhadap sanitasi layak'         : 'Akses_Sanitasi',
    'Persentase rumah tangga yang memiliki akses terhadap air minum layak'        : 'Akses_Air_Minum',
    'Tingkat Pengangguran Terbuka'                                                 : 'TPT',
    'Tingkat Partisipasi Angkatan Kerja'                                           : 'TPAK',
    'PDRB atas Dasar Harga Konstan menurut Pengeluaran (Rupiah)'                  : 'PDRB',
    'Klasifikasi Kemiskinan'                                                       : 'Klasifikasi_Kemiskinan'
}, inplace=True)
print("\n[1] Rename kolom selesai.")

# -----------------------------------------------------------
# 3. TAMBAH KOLOM REGION
# -----------------------------------------------------------
region_map = {
    'ACEH'                  : 'Sumatera',
    'SUMATERA UTARA'        : 'Sumatera',
    'SUMATERA BARAT'        : 'Sumatera',
    'RIAU'                  : 'Sumatera',
    'JAMBI'                 : 'Sumatera',
    'SUMATERA SELATAN'      : 'Sumatera',
    'BENGKULU'              : 'Sumatera',
    'LAMPUNG'               : 'Sumatera',
    'KEP. BANGKA BELITUNG'  : 'Sumatera',
    'KEPULAUAN RIAU'        : 'Sumatera',
    'DKI JAKARTA'           : 'Jawa & Bali',
    'JAWA BARAT'            : 'Jawa & Bali',
    'JAWA TENGAH'           : 'Jawa & Bali',
    'D I YOGYAKARTA'        : 'Jawa & Bali',
    'JAWA TIMUR'            : 'Jawa & Bali',
    'BANTEN'                : 'Jawa & Bali',
    'BALI'                  : 'Jawa & Bali',
    'NUSA TENGGARA BARAT'   : 'Nusa Tenggara',
    'NUSA TENGGARA TIMUR'   : 'Nusa Tenggara',
    'KALIMANTAN BARAT'      : 'Kalimantan',
    'KALIMANTAN TENGAH'     : 'Kalimantan',
    'KALIMANTAN SELATAN'    : 'Kalimantan',
    'KALIMANTAN TIMUR'      : 'Kalimantan',
    'KALIMANTAN UTARA'      : 'Kalimantan',
    'SULAWESI UTARA'        : 'Sulawesi',
    'SULAWESI TENGAH'       : 'Sulawesi',
    'SULAWESI SELATAN'      : 'Sulawesi',
    'SULAWESI TENGGARA'     : 'Sulawesi',
    'GORONTALO'             : 'Sulawesi',
    'SULAWESI BARAT'        : 'Sulawesi',
    'MALUKU'                : 'Maluku & Papua',
    'MALUKU UTARA'          : 'Maluku & Papua',
    'PAPUA BARAT'           : 'Maluku & Papua',
    'PAPUA'                 : 'Maluku & Papua',
}
df['Region'] = df['Provinsi'].map(region_map)
print("[2] Kolom Region ditambahkan.")
print(df['Region'].value_counts().to_string())

# -----------------------------------------------------------
# 4. TAMBAH KOLOM KATEGORI IPM (standar BPS)
# -----------------------------------------------------------
def kategorikan_ipm(ipm):
    if ipm >= 80:   return 'Sangat Tinggi'
    elif ipm >= 70: return 'Tinggi'
    elif ipm >= 60: return 'Sedang'
    else:           return 'Rendah'

df['Kategori_IPM'] = df['IPM'].apply(kategorikan_ipm)
print("\n[3] Kolom Kategori_IPM ditambahkan.")
print(df['Kategori_IPM'].value_counts().to_string())

# -----------------------------------------------------------
# 5. TAMBAH KOLOM LABEL KEMISKINAN
# -----------------------------------------------------------
df['Label_Kemiskinan'] = df['Klasifikasi_Kemiskinan'].map({0: 'Tidak Miskin', 1: 'Miskin'})
print("\n[4] Kolom Label_Kemiskinan ditambahkan.")
print(df['Label_Kemiskinan'].value_counts().to_string())

# -----------------------------------------------------------
# 6. TAMBAH KOLOM KATEGORI P0
# -----------------------------------------------------------
def kategori_p0(p0):
    if p0 < 5:      return 'Sangat Rendah (<5%)'
    elif p0 < 10:   return 'Rendah (5-10%)'
    elif p0 < 15:   return 'Sedang (10-15%)'
    elif p0 < 25:   return 'Tinggi (15-25%)'
    else:           return 'Sangat Tinggi (>25%)'

df['Kategori_P0'] = df['P0_Kemiskinan'].apply(kategori_p0)
print("\n[5] Kolom Kategori_P0 ditambahkan.")

# -----------------------------------------------------------
# 7. KONVERSI PDRB KE MILIAR
# -----------------------------------------------------------
df['PDRB_Miliar'] = (df['PDRB'] / 1_000_000_000).round(2)
print("\n[6] Kolom PDRB_Miliar ditambahkan.")

# -----------------------------------------------------------
# 8. URUTAN KOLOM FINAL
# -----------------------------------------------------------
df = df[[
    'Provinsi', 'Kab_Kota', 'Region',
    'P0_Kemiskinan', 'Kategori_P0', 'Klasifikasi_Kemiskinan', 'Label_Kemiskinan',
    'IPM', 'Kategori_IPM',
    'RLS_Sekolah', 'UHH',
    'Pengeluaran_Kapita', 'PDRB', 'PDRB_Miliar',
    'Akses_Sanitasi', 'Akses_Air_Minum',
    'TPT', 'TPAK'
]]

# -----------------------------------------------------------
# 9. EXPORT FILE 1: dataset_clean.csv (514 baris)
#    -> sep=';' dan decimal=',' agar Tableau (locale Indonesia)
#       langsung membaca kolom angka sebagai Number (Decimal)
#       tanpa perlu "Use Data Interpreter"
# -----------------------------------------------------------
output_1 = os.path.join(BASE_DIR, 'dataset_clean.csv')
df.to_csv(output_1, index=False, sep=';', decimal=',')
print(f"\n[7] dataset_clean.csv disimpan -> {output_1}")
print(f"    Shape: {df.shape}")

# -----------------------------------------------------------
# 10. BUAT & EXPORT FILE 2: dataset_agregat_provinsi.csv (34 baris)
# -----------------------------------------------------------
df_prov = df.groupby(['Provinsi', 'Region']).agg(
    Jumlah_KabKota       = ('Kab_Kota',              'count'),
    Jumlah_Miskin        = ('Klasifikasi_Kemiskinan', 'sum'),
    Rata_P0_Kemiskinan   = ('P0_Kemiskinan',          'mean'),
    Rata_IPM             = ('IPM',                    'mean'),
    Rata_RLS             = ('RLS_Sekolah',             'mean'),
    Rata_UHH             = ('UHH',                     'mean'),
    Rata_Pengeluaran     = ('Pengeluaran_Kapita',      'mean'),
    Rata_Sanitasi        = ('Akses_Sanitasi',          'mean'),
    Rata_Air_Minum       = ('Akses_Air_Minum',         'mean'),
    Rata_TPT             = ('TPT',                     'mean'),
    Rata_TPAK            = ('TPAK',                    'mean'),
    Total_PDRB_Miliar    = ('PDRB_Miliar',             'sum'),
    P0_Max               = ('P0_Kemiskinan',           'max'),
    P0_Min               = ('P0_Kemiskinan',           'min'),
).reset_index()

cols_round = [c for c in df_prov.columns if c.startswith('Rata_') or c in ['P0_Max','P0_Min','Total_PDRB_Miliar']]
df_prov[cols_round] = df_prov[cols_round].round(2)
df_prov['Persen_Daerah_Miskin'] = ((df_prov['Jumlah_Miskin'] / df_prov['Jumlah_KabKota']) * 100).round(1)
df_prov['Kategori_IPM_Provinsi'] = df_prov['Rata_IPM'].apply(kategorikan_ipm)

# -----------------------------------------------------------
#    -> sep=';' dan decimal=',' (sama seperti file 1)
# -----------------------------------------------------------
output_2 = os.path.join(BASE_DIR, 'dataset_agregat_provinsi.csv')
df_prov.to_csv(output_2, index=False, sep=';', decimal=',')
print(f"\n[8] dataset_agregat_provinsi.csv disimpan -> {output_2}")
print(f"    Shape: {df_prov.shape}")

# -----------------------------------------------------------
# 11. SELESAI
# -----------------------------------------------------------
print("\n" + "="*55)
print("  DATA PREPARATION SELESAI!")
print("="*55)
print("  File output di folder yang sama dengan script ini:")
print("  1. dataset_clean.csv              (514 baris, 18 kolom)")
print("  2. dataset_agregat_provinsi.csv   (34 baris, 18 kolom)")
print("  Format: pemisah kolom ';', desimal ','")
print("  (cocok untuk Tableau dengan locale Indonesia,")
print("   tidak perlu centang 'Use Data Interpreter')")
print("="*55)