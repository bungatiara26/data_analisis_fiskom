
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =============================
# CONFIG
# =============================
st.set_page_config(page_title="Dashboard Hasil Ujian", layout="wide")

st.title("📊 Dashboard Mini Hasil Ujian 50 Siswa")
st.markdown("Analisis berbasis data untuk evaluasi pembelajaran")

# =============================
# LOAD DATA
# =============================
uploaded_file = st.file_uploader("Upload file Excel data ujian", type=["xlsx"])

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file)
    
    # Hitung total skor
    df["Total_Skor"] = df.sum(axis=1)
    
    rata_total = df["Total_Skor"].mean()
    nilai_tertinggi = df["Total_Skor"].max()
    nilai_terendah = df["Total_Skor"].min()
    jumlah_siswa = len(df)
    
    # =============================
    # METRIC CARDS
    # =============================
    col1, col2, col3, col4 = st.columns(4)
    
    col1.metric("📈 Rata-rata Nilai", f"{rata_total:.2f}")
    col2.metric("🏆 Nilai Tertinggi", f"{nilai_tertinggi}")
    col3.metric("📉 Nilai Terendah", f"{nilai_terendah}")
    col4.metric("👥 Jumlah Siswa", jumlah_siswa)
    
    st.markdown("---")
    
    # =============================
    # DISTRIBUSI NILAI
    # =============================
    st.subheader("📊 Distribusi Total Skor")
    fig1, ax1 = plt.subplots()
    ax1.hist(df["Total_Skor"], bins=10)
    ax1.set_xlabel("Total Skor")
    ax1.set_ylabel("Frekuensi")
    st.pyplot(fig1)
    
    # =============================
    # RATA-RATA PER SOAL
    # =============================
    st.subheader("📈 Rata-rata Skor per Soal")
    rata_per_soal = df.drop(columns=["Total_Skor"]).mean()
    
    fig2, ax2 = plt.subplots()
    rata_per_soal.plot(kind="bar", ax=ax2)
    ax2.set_ylabel("Rata-rata Skor")
    st.pyplot(fig2)
    
    # =============================
    # RANKING SISWA
    # =============================
    st.subheader("🏅 Ranking 10 Siswa Teratas")
    top10 = df["Total_Skor"].sort_values(ascending=False).head(10)
    st.dataframe(top10.reset_index().rename(columns={"index":"Siswa","Total_Skor":"Total Skor"}))
    
    # =============================
    # SEGMENTASI NILAI
    # =============================
    st.subheader("📌 Segmentasi Nilai")
    
    def kategori(nilai):
        if nilai >= 70:
            return "Tinggi"
        elif nilai >= 50:
            return "Sedang"
        else:
            return "Rendah"
    
    df["Kategori"] = df["Total_Skor"].apply(kategori)
    segmentasi = df["Kategori"].value_counts()
    
    fig3, ax3 = plt.subplots()
    segmentasi.plot(kind="bar", ax=ax3)
    ax3.set_ylabel("Jumlah Siswa")
    st.pyplot(fig3)
    
else:
    st.info("Silakan upload file Excel untuk menampilkan dashboard.")
