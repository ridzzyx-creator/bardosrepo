import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Konfigurasi halaman
st.set_page_config(page_title="Dashboard Kelayakan Pendidikan", layout="wide")

st.title("📚 Dashboard Kelayakan Pendidikan Indonesia")

# Load Data
df = pd.read_csv("kelayakan-pendidikan-indonesia.csv")

# Hapus kolom kosong
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Tampilkan data
st.subheader("Dataset")
st.dataframe(df)

# Statistik Ringkas
st.subheader("Statistik Deskriptif")
st.write(df.describe())

# Pilih Provinsi
provinsi = st.selectbox(
    "Pilih Provinsi",
    df["Provinsi"]
)

data_prov = df[df["Provinsi"] == provinsi]

st.subheader(f"Data {provinsi}")
st.dataframe(data_prov)

# Grafik Sekolah dan Siswa
st.subheader("Jumlah Sekolah dan Siswa")

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    df["Provinsi"],
    df["Sekolah"]
)

plt.xticks(rotation=90)
plt.ylabel("Jumlah Sekolah")
plt.tight_layout()

st.pyplot(fig)

# Grafik Putus Sekolah
st.subheader("Jumlah Putus Sekolah")

fig2, ax2 = plt.subplots(figsize=(10,5))

ax2.bar(
    df["Provinsi"],
    df["Putus Sekolah"]
)

plt.xticks(rotation=90)
plt.ylabel("Jumlah")
plt.tight_layout()

st.pyplot(fig2)

# Top 10 Putus Sekolah
st.subheader("Top 10 Provinsi Putus Sekolah Tertinggi")

top10 = df.sort_values(
    by="Putus Sekolah",
    ascending=False
).head(10)

st.dataframe(top10[["Provinsi","Putus Sekolah"]])

# Grafik Kondisi Ruang Kelas
st.subheader("Kondisi Ruang Kelas")

ruang = [
    "Ruang kelas(baik)",
    "Ruang kelas(rusak ringan)",
    "Ruang kelas(rusak sedang)",
    "Ruang kelas(rusak berat)"
]

total_ruang = df[ruang].sum()

fig3, ax3 = plt.subplots()

ax3.pie(
    total_ruang,
    labels=ruang,
    autopct="%1.1f%%"
)

st.pyplot(fig3)