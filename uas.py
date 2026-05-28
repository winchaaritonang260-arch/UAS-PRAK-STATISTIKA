# ============================================================
# UAS PRAKTIKUM STATISTIKA DAN PROBABILITAS
# Analisis Data Penjualan Global Super Store
# Institut Agama Kristen Negeri Tarutung
# Dosen: Rony Genevent T Marpaung, M.Si.
# ============================================================

# ============================================================
# TAHAP 1: PERSIAPAN DATA
# ============================================================

# 1) Import package yang dibutuhkan
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Pengaturan tampilan
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', '{:.2f}'.format)
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 11

# ============================================================
# 2) Baca dataset
# File Excel harus berada di folder yang SAMA dengan file uas.py
# ============================================================
data = pd.read_excel("data_uas_phyton.xlsx")

# ============================================================
# 3) Tampilkan 6 data pertama
# ============================================================
print("=" * 60)
print("TAHAP 1 - PERSIAPAN DATA")
print("=" * 60)

print("\n[3] 6 Data Pertama:")
print(data.head(6))

# ============================================================
# 4) Tampilkan 6 data terakhir
# ============================================================
print("\n[4] 6 Data Terakhir:")
print(data.tail(6))

# ============================================================
# 5) Tampilkan struktur data
# ============================================================
print("\n[5] Struktur Data (info):")
print(data.info())

# ============================================================
# 6) Tampilkan ringkasan statistik awal
# ============================================================
print("\n[6] Ringkasan Statistik Awal:")
print(data.describe(include='all'))

# ============================================================
# 7) Tampilkan jumlah baris dan kolom
# ============================================================
print(f"\n[7] Jumlah Baris dan Kolom: {data.shape[0]} baris, {data.shape[1]} kolom")


# ============================================================
# TAHAP 2: ANALISIS STATISTIK DESKRIPTIF DASAR
# ============================================================
print("\n" + "=" * 60)
print("TAHAP 2 - ANALISIS STATISTIK DESKRIPTIF DASAR")
print("=" * 60)

# 1) Rata-rata penjualan berdasarkan kolom Sales
rata_rata_sales = data['Sales'].mean()
print(f"\n[1] Rata-rata Penjualan (Sales): {rata_rata_sales:.2f}")

# 2) Nilai statistik penjualan
print("\n[2] Nilai Statistik Penjualan:")
print(f"    a. Penjualan Minimum        : {data['Sales'].min():.2f}")
print(f"    b. Penjualan Maksimum       : {data['Sales'].max():.2f}")
print(f"    c. Median Penjualan         : {data['Sales'].median():.2f}")
print(f"    d. Standar Deviasi Penjualan: {data['Sales'].std():.2f}")
print(f"    e. Kuartil Pertama (Q1)     : {data['Sales'].quantile(0.25):.2f}")
print(f"    f. Kuartil Ketiga  (Q3)     : {data['Sales'].quantile(0.75):.2f}")

# 3) Top 10 Order ID dengan nilai penjualan terbesar
print("\n[3] Top 10 Order ID dengan Nilai Penjualan Terbesar:")
top10_terbesar = data.groupby('Order ID')['Sales'].sum().nlargest(10).reset_index()
top10_terbesar.columns = ['Order ID', 'Total Sales']
print(top10_terbesar.to_string(index=False))

# 4) Top 10 Order ID dengan nilai penjualan terkecil
print("\n[4] Top 10 Order ID dengan Nilai Penjualan Terkecil:")
top10_terkecil = data.groupby('Order ID')['Sales'].sum().nsmallest(10).reset_index()
top10_terkecil.columns = ['Order ID', 'Total Sales']
print(top10_terkecil.to_string(index=False))

# 5) Jumlah transaksi berdasarkan berbagai kategori
print("\n[5] Jumlah Transaksi:")
kolom_kategori = ['Ship Mode', 'Segment', 'Region', 'Category', 'Sub-Category', 'Order Priority']
label = ['a', 'b', 'c', 'd', 'e', 'f']
for i, kolom in enumerate(kolom_kategori):
    if kolom in data.columns:
        print(f"\n  {label[i]}. Berdasarkan {kolom}:")
        print(data[kolom].value_counts().to_string())
    else:
        print(f"\n  [!] Kolom '{kolom}' tidak ditemukan dalam dataset.")

# 6) Total penjualan berdasarkan berbagai kategori
print("\n[6] Total Penjualan:")
for i, kolom in enumerate(kolom_kategori):
    if kolom in data.columns:
        print(f"\n  {label[i]}. Berdasarkan {kolom}:")
        total = data.groupby(kolom)['Sales'].sum().sort_values(ascending=False)
        print(total.to_string())

# 7) Total, rata-rata, minimum, maksimum untuk kolom numerik tertentu
print("\n[7] Statistik Kolom Numerik:")
kolom_numerik = ['Quantity', 'Discount', 'Profit', 'Shipping Cost']
label_num = ['a', 'b', 'c', 'd']
for i, kolom in enumerate(kolom_numerik):
    if kolom in data.columns:
        print(f"\n  {label_num[i]}. Kolom: {kolom}")
        print(f"     Total    : {data[kolom].sum():.2f}")
        print(f"     Rata-rata: {data[kolom].mean():.2f}")
        print(f"     Minimum  : {data[kolom].min():.2f}")
        print(f"     Maksimum : {data[kolom].max():.2f}")
    else:
        print(f"\n  [!] Kolom '{kolom}' tidak ditemukan.")

# 8) Interpretasi singkat statistik deskriptif
print("""
[8] INTERPRETASI STATISTIK DESKRIPTIF:
    - Rata-rata penjualan menunjukkan nilai transaksi rata-rata per baris data.
    - Standar deviasi yang tinggi mengindikasikan variasi penjualan yang besar
      antar transaksi, artinya ada transaksi bernilai sangat kecil maupun sangat besar.
    - Median yang lebih kecil dari rata-rata mengindikasikan distribusi penjualan
      condong ke kanan (right-skewed), didominasi oleh transaksi kecil namun ada
      beberapa transaksi bernilai sangat tinggi.
    - Kuartil pertama (Q1) dan ketiga (Q3) menunjukkan sebaran 50% data tengah.
""")


# ============================================================
# TAHAP 3: ANALISIS PENJUALAN BERDASARKAN LOKASI
# ============================================================
print("\n" + "=" * 60)
print("TAHAP 3 - ANALISIS PENJUALAN BERDASARKAN LOKASI")
print("=" * 60)

# 1) Top 5 Kota dengan total penjualan terbesar
print("\n[1] Top 5 Kota dengan Total Penjualan Terbesar:")
top5_kota = data.groupby('City')['Sales'].sum().nlargest(5).reset_index()
top5_kota.columns = ['City', 'Total Sales']
print(top5_kota.to_string(index=False))

# 2) Visualisasi Top 5 Kota
fig, ax = plt.subplots(figsize=(10, 6))
colors = sns.color_palette("Blues_r", len(top5_kota))
bars = ax.barh(top5_kota['City'], top5_kota['Total Sales'], color=colors)
ax.set_title('Top 5 Kota dengan Total Penjualan Terbesar', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Total Penjualan (Sales)', fontsize=12)
ax.set_ylabel('Kota', fontsize=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
for bar, val in zip(bars, top5_kota['Total Sales']):
    ax.text(bar.get_width() + top5_kota['Total Sales'].max() * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f'{val:,.0f}', va='center', fontsize=10)
plt.tight_layout()
plt.savefig('tahap3_top5_kota.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap3_top5_kota.png")

# 3) Top 5 State dengan total penjualan terbesar
print("\n[3] Top 5 State/Provinsi dengan Total Penjualan Terbesar:")
top5_state = data.groupby('State')['Sales'].sum().nlargest(5).reset_index()
top5_state.columns = ['State', 'Total Sales']
print(top5_state.to_string(index=False))

# 4) Visualisasi Top 5 State
fig, ax = plt.subplots(figsize=(10, 6))
colors = sns.color_palette("Greens_r", len(top5_state))
bars = ax.barh(top5_state['State'], top5_state['Total Sales'], color=colors)
ax.set_title('Top 5 State/Provinsi dengan Total Penjualan Terbesar', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Total Penjualan (Sales)', fontsize=12)
ax.set_ylabel('State/Provinsi', fontsize=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
for bar, val in zip(bars, top5_state['Total Sales']):
    ax.text(bar.get_width() + top5_state['Total Sales'].max() * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f'{val:,.0f}', va='center', fontsize=10)
plt.tight_layout()
plt.savefig('tahap3_top5_state.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap3_top5_state.png")

# 5) Top 5 Region dengan total penjualan terbesar
print("\n[5] Top 5 Region dengan Total Penjualan Terbesar:")
top5_region = data.groupby('Region')['Sales'].sum().nlargest(5).reset_index()
top5_region.columns = ['Region', 'Total Sales']
print(top5_region.to_string(index=False))

# 6) Visualisasi total penjualan berdasarkan Region
fig, ax = plt.subplots(figsize=(10, 6))
colors = sns.color_palette("Oranges_r", len(top5_region))
bars = ax.bar(top5_region['Region'], top5_region['Total Sales'], color=colors, edgecolor='white')
ax.set_title('Total Penjualan Berdasarkan Region', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Total Penjualan (Sales)', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
for bar, val in zip(bars, top5_region['Total Sales']):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + top5_region['Total Sales'].max() * 0.01,
            f'{val:,.0f}', ha='center', fontsize=10)
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('tahap3_penjualan_region.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap3_penjualan_region.png")

# 7) Total Profit berdasarkan Region
print("\n[7] Total Profit Berdasarkan Region:")
profit_region = data.groupby('Region')['Profit'].sum().reset_index()
profit_region.columns = ['Region', 'Total Profit']
print(profit_region.to_string(index=False))

# 8) Visualisasi total profit berdasarkan Region
fig, ax = plt.subplots(figsize=(10, 6))
colors_profit = ['#2ecc71' if v >= 0 else '#e74c3c' for v in profit_region['Total Profit']]
bars = ax.bar(profit_region['Region'], profit_region['Total Profit'], color=colors_profit, edgecolor='white')
ax.set_title('Total Profit Berdasarkan Region', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Total Profit', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
ax.axhline(0, color='black', linewidth=0.8)
for bar, val in zip(bars, profit_region['Total Profit']):
    offset = profit_region['Total Profit'].abs().max() * 0.02
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + offset if val >= 0 else bar.get_height() - offset * 2,
            f'{val:,.0f}', ha='center', fontsize=10)
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('tahap3_profit_region.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap3_profit_region.png")

# 9) Interpretasi analisis berdasarkan lokasi
print("""
[9] INTERPRETASI ANALISIS PENJUALAN BERDASARKAN LOKASI:
    - Kota-kota besar mendominasi total penjualan, menunjukkan konsentrasi
      pelanggan dan daya beli yang lebih tinggi di pusat ekonomi.
    - Beberapa state mencatat penjualan jauh lebih besar dibanding lainnya,
      mencerminkan potensi pasar yang tidak merata secara geografis.
    - Terdapat perbedaan signifikan antar region, baik dari sisi penjualan
      maupun profit, yang mengindikasikan perlunya strategi pemasaran
      yang berbeda untuk setiap wilayah.
""")


# ============================================================
# TAHAP 4: ANALISIS PENJUALAN BERDASARKAN PRODUK
# ============================================================
print("\n" + "=" * 60)
print("TAHAP 4 - ANALISIS PENJUALAN BERDASARKAN PRODUK")
print("=" * 60)

# 1) Total penjualan berdasarkan Category
print("\n[1] Total Penjualan Berdasarkan Category:")
sales_category = data.groupby('Category')['Sales'].sum().sort_values(ascending=False).reset_index()
sales_category.columns = ['Category', 'Total Sales']
print(sales_category.to_string(index=False))

# 2) Visualisasi total penjualan berdasarkan Category (Pie Chart)
fig, ax = plt.subplots(figsize=(8, 6))
colors = sns.color_palette("Set2", len(sales_category))
wedges, texts, autotexts = ax.pie(
    sales_category['Total Sales'],
    labels=sales_category['Category'],
    autopct='%1.1f%%',
    colors=colors,
    startangle=90,
    pctdistance=0.85,
    wedgeprops=dict(width=0.5)
)
ax.set_title('Total Penjualan Berdasarkan Category', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('tahap4_penjualan_category.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap4_penjualan_category.png")

# 3) Top 5 Sub-Category dengan total penjualan terbesar
print("\n[3] Top 5 Sub-Category dengan Total Penjualan Terbesar:")
top5_subcat = data.groupby('Sub-Category')['Sales'].sum().nlargest(5).reset_index()
top5_subcat.columns = ['Sub-Category', 'Total Sales']
print(top5_subcat.to_string(index=False))

# 4) Visualisasi Top 5 Sub-Category
fig, ax = plt.subplots(figsize=(10, 6))
colors = sns.color_palette("Purples_r", len(top5_subcat))
bars = ax.barh(top5_subcat['Sub-Category'], top5_subcat['Total Sales'], color=colors)
ax.set_title('Top 5 Sub-Category dengan Total Penjualan Terbesar', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Total Penjualan (Sales)', fontsize=12)
ax.set_ylabel('Sub-Category', fontsize=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
for bar, val in zip(bars, top5_subcat['Total Sales']):
    ax.text(bar.get_width() + top5_subcat['Total Sales'].max() * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f'{val:,.0f}', va='center', fontsize=10)
plt.tight_layout()
plt.savefig('tahap4_top5_subcategory.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap4_top5_subcategory.png")

# 5) Rata-rata penjualan berdasarkan Category
print("\n[5] Rata-rata Penjualan Berdasarkan Category:")
avg_cat = data.groupby('Category')['Sales'].mean().reset_index()
avg_cat.columns = ['Category', 'Rata-rata Sales']
print(avg_cat.to_string(index=False))

# 6) Rata-rata penjualan berdasarkan Sub-Category
print("\n[6] Rata-rata Penjualan Berdasarkan Sub-Category:")
avg_subcat = data.groupby('Sub-Category')['Sales'].mean().sort_values(ascending=False).reset_index()
avg_subcat.columns = ['Sub-Category', 'Rata-rata Sales']
print(avg_subcat.to_string(index=False))

# 7) Total Quantity berdasarkan Category
print("\n[7] Total Quantity Berdasarkan Category:")
qty_cat = data.groupby('Category')['Quantity'].sum().reset_index()
qty_cat.columns = ['Category', 'Total Quantity']
print(qty_cat.to_string(index=False))

# 8) Total Quantity berdasarkan Sub-Category
print("\n[8] Total Quantity Berdasarkan Sub-Category:")
qty_subcat = data.groupby('Sub-Category')['Quantity'].sum().sort_values(ascending=False).reset_index()
qty_subcat.columns = ['Sub-Category', 'Total Quantity']
print(qty_subcat.to_string(index=False))

# 9) Total Profit berdasarkan Category
print("\n[9] Total Profit Berdasarkan Category:")
profit_cat = data.groupby('Category')['Profit'].sum().reset_index()
profit_cat.columns = ['Category', 'Total Profit']
print(profit_cat.to_string(index=False))

# 10) Total Profit berdasarkan Sub-Category
print("\n[10] Total Profit Berdasarkan Sub-Category:")
profit_subcat = data.groupby('Sub-Category')['Profit'].sum().sort_values(ascending=False).reset_index()
profit_subcat.columns = ['Sub-Category', 'Total Profit']
print(profit_subcat.to_string(index=False))

# 11) Interpretasi analisis produk
print("""
[11] INTERPRETASI ANALISIS PENJUALAN BERDASARKAN PRODUK:
    - Technology merupakan kategori dengan total penjualan dan profit tertinggi,
      menunjukkan bahwa produk teknologi memiliki nilai jual dan margin yang tinggi.
    - Furniture memiliki penjualan yang cukup besar namun profitnya cenderung rendah
      atau bahkan negatif pada beberapa sub-kategori, menandakan biaya yang tinggi.
    - Office Supplies memiliki volume transaksi terbanyak (quantity tinggi) namun
      nilai penjualan per unit lebih rendah.
    - Sub-kategori dengan penjualan tertinggi layak mendapat prioritas promosi dan
      manajemen stok yang lebih baik.
""")


# ============================================================
# TAHAP 5: VISUALISASI PENJUALAN BERDASARKAN VARIABEL KATEGORI
# ============================================================
print("\n" + "=" * 60)
print("TAHAP 5 - VISUALISASI PENJUALAN BERDASARKAN VARIABEL KATEGORI")
print("=" * 60)

# ---- Fungsi bantu bar chart ----
def bar_chart(data_series, title, xlabel, ylabel,
              color_palette="Blues_r", filename=None, horizontal=False):
    fig, ax = plt.subplots(figsize=(10, 6))
    df = data_series.reset_index()
    df.columns = [xlabel, ylabel]
    colors = sns.color_palette(color_palette, len(df))
    if horizontal:
        bars = ax.barh(df[xlabel], df[ylabel], color=colors)
        ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
        for bar, val in zip(bars, df[ylabel]):
            ax.text(bar.get_width() + df[ylabel].max() * 0.01,
                    bar.get_y() + bar.get_height() / 2,
                    f'{val:,.0f}', va='center', fontsize=9)
    else:
        bars = ax.bar(df[xlabel], df[ylabel], color=colors, edgecolor='white')
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
        for bar, val in zip(bars, df[ylabel]):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + df[ylabel].max() * 0.01,
                    f'{val:,.0f}', ha='center', fontsize=9)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    plt.xticks(rotation=30, ha='right')
    plt.tight_layout()
    if filename:
        plt.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"  >> Grafik disimpan: {filename}")
    plt.show()

# 1) Total penjualan berdasarkan Ship Mode
print("\n[1] Visualisasi Total Penjualan Berdasarkan Ship Mode:")
bar_chart(
    data.groupby('Ship Mode')['Sales'].sum().sort_values(ascending=False),
    'Total Penjualan Berdasarkan Ship Mode',
    'Ship Mode', 'Total Sales',
    color_palette='Blues_r',
    filename='tahap5_1_shipmode.png'
)
print("""
  Interpretasi: Standard Class mendominasi penjualan karena biaya pengiriman
  lebih terjangkau. First Class dan Same Day digunakan untuk pesanan mendesak
  dengan nilai transaksi yang cenderung lebih tinggi.
""")

# 2) Total penjualan berdasarkan Segment
print("\n[2] Visualisasi Total Penjualan Berdasarkan Segment:")
bar_chart(
    data.groupby('Segment')['Sales'].sum().sort_values(ascending=False),
    'Total Penjualan Berdasarkan Segment',
    'Segment', 'Total Sales',
    color_palette='Greens_r',
    filename='tahap5_2_segment.png'
)
print("""
  Interpretasi: Consumer segment memiliki jumlah transaksi terbesar karena
  mencakup pelanggan individu yang lebih banyak. Corporate dan Home Office
  berkontribusi pada nilai penjualan per transaksi yang lebih tinggi.
""")

# 3) Total penjualan berdasarkan Region
print("\n[3] Visualisasi Total Penjualan Berdasarkan Region:")
bar_chart(
    data.groupby('Region')['Sales'].sum().sort_values(ascending=False),
    'Total Penjualan Berdasarkan Region',
    'Region', 'Total Sales',
    color_palette='Oranges_r',
    filename='tahap5_3_region.png'
)
print("""
  Interpretasi: Region dengan penjualan tertinggi mencerminkan konsentrasi
  pasar yang lebih besar. Perbedaan antar region mengindikasikan potensi
  pengembangan di region yang masih rendah.
""")

# 4) Total penjualan berdasarkan Category
print("\n[4] Visualisasi Total Penjualan Berdasarkan Category:")
bar_chart(
    data.groupby('Category')['Sales'].sum().sort_values(ascending=False),
    'Total Penjualan Berdasarkan Category',
    'Category', 'Total Sales',
    color_palette='Purples_r',
    filename='tahap5_4_category.png'
)
print("""
  Interpretasi: Technology mendominasi penjualan diikuti Furniture dan Office
  Supplies. Produk teknologi memiliki harga satuan lebih tinggi sehingga
  berkontribusi lebih besar pada total penjualan.
""")

# 5) Total penjualan berdasarkan Order Priority
print("\n[5] Visualisasi Total Penjualan Berdasarkan Order Priority:")
bar_chart(
    data.groupby('Order Priority')['Sales'].sum().sort_values(ascending=False),
    'Total Penjualan Berdasarkan Order Priority',
    'Order Priority', 'Total Sales',
    color_palette='Reds_r',
    filename='tahap5_5_orderpriority.png'
)
print("""
  Interpretasi: Sebagian besar penjualan berasal dari pesanan Medium dan High
  Priority. Pesanan Critical mencerminkan kebutuhan mendesak yang biasanya
  memiliki biaya pengiriman lebih tinggi.
""")

# 6) Visualisasi kombinasi Region dan Category
print("\n[6] Visualisasi Total Penjualan: Kombinasi Region dan Category:")
pivot_rc = data.groupby(['Region', 'Category'])['Sales'].sum().unstack()
fig, ax = plt.subplots(figsize=(12, 6))
pivot_rc.plot(kind='bar', ax=ax, colormap='Set2', edgecolor='white')
ax.set_title('Total Penjualan Berdasarkan Kombinasi Region dan Category',
             fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Total Penjualan', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
ax.legend(title='Category', bbox_to_anchor=(1.01, 1), loc='upper left')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('tahap5_6_region_category.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap5_6_region_category.png")
print("""
  Interpretasi: Technology menjadi kontributor terbesar di hampir semua region.
  Perbedaan komposisi kategori antar region dapat menjadi dasar strategi
  pemasaran yang lebih tertarget.
""")

# 7) Visualisasi kombinasi Ship Mode dan Category
print("\n[7] Visualisasi Total Penjualan: Kombinasi Ship Mode dan Category:")
pivot_sc = data.groupby(['Ship Mode', 'Category'])['Sales'].sum().unstack()
fig, ax = plt.subplots(figsize=(12, 6))
pivot_sc.plot(kind='bar', ax=ax, colormap='tab10', edgecolor='white')
ax.set_title('Total Penjualan Berdasarkan Kombinasi Ship Mode dan Category',
             fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Ship Mode', fontsize=12)
ax.set_ylabel('Total Penjualan', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
ax.legend(title='Category', bbox_to_anchor=(1.01, 1), loc='upper left')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('tahap5_7_shipmode_category.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap5_7_shipmode_category.png")
print("""
  Interpretasi: Standard Class digunakan dominan untuk semua kategori.
  Produk Technology lebih sering dikirim menggunakan metode yang lebih cepat
  dibandingkan kategori lain, menunjukkan urgensi lebih tinggi.
""")

# 8) Visualisasi kombinasi Segment dan Category
print("\n[8] Visualisasi Total Penjualan: Kombinasi Segment dan Category:")
pivot_seg = data.groupby(['Segment', 'Category'])['Sales'].sum().unstack()
fig, ax = plt.subplots(figsize=(12, 6))
pivot_seg.plot(kind='bar', ax=ax, colormap='Paired', edgecolor='white')
ax.set_title('Total Penjualan Berdasarkan Kombinasi Segment dan Category',
             fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Segment', fontsize=12)
ax.set_ylabel('Total Penjualan', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
ax.legend(title='Category', bbox_to_anchor=(1.01, 1), loc='upper left')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('tahap5_8_segment_category.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap5_8_segment_category.png")
print("""
  Interpretasi: Consumer segment memiliki penjualan paling tersebar di semua
  kategori. Corporate cenderung membeli lebih banyak produk Technology,
  sementara Home Office lebih banyak pada Office Supplies.
""")

# 9) Visualisasi total profit berdasarkan Order Priority
print("\n[9] Visualisasi Total Profit Berdasarkan Order Priority:")
profit_priority = data.groupby('Order Priority')['Profit'].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(10, 6))
colors = ['#2ecc71' if v >= 0 else '#e74c3c' for v in profit_priority.values]
bars = ax.bar(profit_priority.index, profit_priority.values, color=colors, edgecolor='white')
ax.set_title('Total Profit Berdasarkan Order Priority', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Order Priority', fontsize=12)
ax.set_ylabel('Total Profit', fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
ax.axhline(0, color='black', linewidth=0.8)
for bar, val in zip(bars, profit_priority.values):
    offset = profit_priority.abs().max() * 0.02
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + offset if val >= 0 else bar.get_height() - offset * 2,
            f'{val:,.0f}', ha='center', fontsize=10)
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('tahap5_9_profit_orderpriority.png', dpi=150, bbox_inches='tight')
plt.show()
print("  >> Grafik disimpan: tahap5_9_profit_orderpriority.png")
print("""
  Interpretasi: Profit yang dihasilkan dari setiap Order Priority menunjukkan
  apakah pesanan dengan urgensi tertentu menguntungkan atau tidak. Pesanan
  Critical dan High Priority membutuhkan biaya pengiriman lebih tinggi sehingga
  margin profit perlu diperhatikan secara khusus.
""")

# ============================================================
# KESIMPULAN AKHIR
# ============================================================
print("\n" + "=" * 60)
print("KESIMPULAN AKHIR ANALISIS DATA PENJUALAN GLOBAL SUPER STORE")
print("=" * 60)
print("""
Berdasarkan seluruh analisis yang telah dilakukan, berikut adalah kesimpulan utama:

1. DATA & STATISTIK:
   - Dataset memiliki ribuan transaksi dengan variasi nilai penjualan yang besar
     (distribusi right-skewed / condong ke kanan).
   - Median lebih representatif daripada rata-rata karena adanya outlier tinggi.

2. LOKASI:
   - Beberapa kota dan state mendominasi penjualan total, menunjukkan konsentrasi
     pasar di wilayah tertentu.
   - Profit antar region bervariasi; perlu evaluasi biaya operasional di region
     dengan profit rendah.

3. PRODUK:
   - Technology adalah kategori terlaris dan paling menguntungkan.
   - Furniture perlu evaluasi strategi harga karena margin profit cenderung rendah.
   - Office Supplies memiliki volume tinggi namun nilai per unit rendah.

4. DISTRIBUSI KATEGORI:
   - Standard Class adalah metode pengiriman paling banyak digunakan.
   - Consumer segment mendominasi jumlah transaksi.
   - Pesanan dengan berbagai prioritas perlu dikelola untuk memaksimalkan profit.

5. REKOMENDASI:
   - Fokuskan pemasaran pada kategori Technology di region dengan pertumbuhan tinggi.
   - Evaluasi dan optimalkan biaya di segmen Furniture.
   - Tingkatkan layanan di kota-kota berpotensi yang belum dimaksimalkan.
""")

print("=" * 60)
print("ANALISIS SELESAI - Semua grafik telah disimpan di folder yang sama.")
print("=" * 60)