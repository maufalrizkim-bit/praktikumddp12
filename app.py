import streamlit as st
import pandas as pd

# Konfigurasi halamanpython -m streamlit run app.py
st.set_page_config(page_title="Dashboard Penjualan Kantin", layout="wide")

st.title("📊 Dashboard Penjualan Kantin Harian")
st.write("Monitoring pendapatan dan menu terlaris di kantin kampus.")

# Membaca file CSV
df = pd.read_csv("penjualan_kantin.csv")

# Menghitung kolom Total Pendapatan
df["Total_Pendapatan"] = df["Harga"] * df["Terjual"]

# --- SIDEBAR FILTER ---
st.sidebar.header("Filter Data")

# Filter Kategori
kategori_pilihan = st.sidebar.multiselect(
    "Pilih Kategori Menu:",
    options=df["Kategori"].unique(),
    default=df["Kategori"].unique()
)

# Filter Tanggal
tanggal_pilihan = st.sidebar.multiselect(
    "Pilih Tanggal:",
    options=df["Tanggal"].unique(),
    default=df["Tanggal"].unique()
)

# Menerapkan filter ke dataframe
df_filtered = df[
    (df["Kategori"].isin(kategori_pilihan)) & 
    (df["Tanggal"].isin(tanggal_pilihan))
]

# --- METRICS ---
st.subheader("Ringkasan Penjualan")
col1, col2, col3 = st.columns(3)

total_pendapatan = df_filtered["Total_Pendapatan"].sum()
total_porsi = df_filtered["Terjual"].sum()
rata_rata_harian = df_filtered.groupby("Tanggal")["Total_Pendapatan"].sum().mean() if not df_filtered.empty else 0

col1.metric("Total Pendapatan", f"Rp {total_pendapatan:,.0f}".replace(",", "."))
col2.metric("Total Porsi Terjual", f"{total_porsi} Porsi")
col3.metric("Rata-rata Pendapatan/Hari", f"Rp {rata_rata_harian:,.0f}".replace(",", "."))

st.divider()

# --- GRAFIK ---
st.subheader("Grafik Pendapatan per Menu")
if not df_filtered.empty:
    pendapatan_per_menu = df_filtered.groupby("Menu")["Total_Pendapatan"].sum().sort_values(ascending=False)
    st.bar_chart(pendapatan_per_menu)
else:
    st.warning("Data kosong. Silakan pilih minimal satu kategori dan tanggal di sidebar.")

# --- TABEL DATA ---
with st.expander("Lihat Detail Data CSV"):
    st.dataframe(df_filtered, use_container_width=True)