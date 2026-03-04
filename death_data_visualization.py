import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Konfigurasi halaman
st.set_page_config(page_title="Aplikasi Dataset Kematian", layout="wide")

# Fungsi untuk memuat data (cache agar tidak di-load ulang)
@st.cache_data
def load_data():
    df = pd.read_csv("kematian.csv")
    # Pastikan kolom 'Total Deaths' bersifat numerik
    df["Total Deaths"] = pd.to_numeric(df["Total Deaths"], errors="coerce")
    return df

# Muat dataset
df = load_data()

# Judul aplikasi
st.title("Aplikasi Pengelolaan Dataset Kematian")

# Widget number input untuk menentukan jumlah baris yang ditampilkan di tabel
max_rows = len(df)
display_rows = st.number_input(
    "Jumlah data yang ditampilkan pada tabel", 
    min_value=1, max_value=max_rows, value=10, step=1
)

# Buat tiga tab
tab1, tab2, tab3 = st.tabs(["Filter Tabel", "Line Plot", "Bar Chart"])

with tab1:
    st.subheader("Filter Data Berdasarkan Jenis Bencana (Type)")
    if "Type" in df.columns:
        # Ambil nilai unik dari kolom Type untuk dropdown
        type_options = df["Type"].unique()
        selected_type = st.selectbox("Pilih Jenis Bencana (Type)", type_options)
        filtered_df = df[df["Type"] == selected_type]
        st.dataframe(filtered_df.head(display_rows))
    else:
        st.error("Kolom 'Type' tidak ditemukan dalam dataset.")

with tab2:
    st.subheader("Line Plot Rata-rata Total Deaths per Tahun")
    if "Year" in df.columns and "Total Deaths" in df.columns:
        # Pastikan kolom Year bernilai numerik
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
        df = df.dropna(subset=["Year"])
        df["Year"] = df["Year"].astype(int) 
        
        # Hitung rata-rata Total Deaths per Tahun
        avg_df = df.groupby("Year")["Total Deaths"].mean().reset_index()
        avg_df = avg_df.sort_values(by="Year")

        # Tampilkan tabel
        st.dataframe(avg_df.head(display_rows))
        
        # Buat line plot dengan matplotlib
        fig, ax = plt.subplots()
        ax.plot(avg_df["Year"], avg_df["Total Deaths"], marker="o", linestyle="-", color="blue")
        ax.set_title("Rata-rata Total Deaths per Tahun (Line Plot)")
        ax.set_xlabel("Tahun")
        ax.set_ylabel("Rata-rata Total Deaths")
        ax.grid(True)
        st.pyplot(fig)
    else:
        st.error("Kolom 'Year' atau 'Total Deaths' tidak ditemukan dalam dataset.")

with tab3:
    st.subheader("Bar Chart Total Deaths per Tahun")
    if "Year" in df.columns and "Total Deaths" in df.columns:
        # Pastikan kolom Year bernilai numerik
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
        df = df.dropna(subset=["Year"])
        df["Year"] = df["Year"].astype(int)
        
        # Hitung total Total Deaths per Tahun
        agg_df = df.groupby("Year")["Total Deaths"].mean().reset_index()
        agg_df = agg_df.sort_values(by="Year")
        
        # Buat bar chart dengan matplotlib
        fig, ax = plt.subplots()
        ax.bar(agg_df["Year"], agg_df["Total Deaths"], color="green")
        ax.set_title("Total Deaths per Tahun (Bar Chart)")
        ax.set_xlabel("Tahun")
        ax.set_ylabel("Total Deaths")
        ax.grid(True)
        st.pyplot(fig)
    else:
        st.error("Kolom 'Year' atau 'Total Deaths' tidak ditemukan dalam dataset.")
