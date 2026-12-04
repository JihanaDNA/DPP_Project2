import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dashboard Pengeluaran Bulanan", page_icon="💸", layout="wide")

st.title("💸 Dashboard Pengeluaran Bulanan")
st.caption("Tugas 2 - Dashboard dari CSV, dideploy di Streamlit Community Cloud")


@st.cache_data
def load_data():
    df = pd.read_csv("pengeluaran.csv", parse_dates=["tanggal"])
    return df


df = load_data()

# ---------- Sidebar: filter ----------
st.sidebar.header("Filter")

urutan_bulan = ["Oktober", "November", "Desember"]
bulan_pilihan = st.sidebar.multiselect(
    "Bulan", options=urutan_bulan, default=urutan_bulan
)
kategori_pilihan = st.sidebar.multiselect(
    "Kategori",
    options=sorted(df["kategori"].unique()),
    default=sorted(df["kategori"].unique()),
)

data = df[df["bulan"].isin(bulan_pilihan) & df["kategori"].isin(kategori_pilihan)]

if data.empty:
    st.warning("Tidak ada data untuk filter yang dipilih.")
    st.stop()

# ---------- Metric ----------
col1, col2 = st.columns(2)
col1.metric("Total pengeluaran", f"Rp {data['jumlah'].sum():,.0f}".replace(",", "."))
col2.metric(
    "Rata-rata per transaksi",
    f"Rp {data['jumlah'].mean():,.0f}".replace(",", "."),
)

# ---------- Grafik ----------
st.subheader("Pengeluaran per kategori")
per_kategori = data.groupby("kategori")["jumlah"].sum().sort_values(ascending=False)
st.bar_chart(per_kategori)

# ---------- Tabel ----------
with st.expander("Lihat data"):
    st.dataframe(data.sort_values("tanggal"), use_container_width=True)
