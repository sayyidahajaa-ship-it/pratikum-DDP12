from pathlib import Path
import pandas as pd
import streamlit as st

st.title("penjualan kantin")
st.caption("Aplikasi untuk memantau penjualan kantin")

# membaca dataset dan hitung omset penjualan
data = pd.read.cvs(
    Path(__file__).with_name ("penjualan_kantin.cvs"),
    parse_dates=["tanggal"]
)
data["omzet"] = data["harga_satuam"] * data["jumlah"]

# filter di sidebar
periode = st.sidebar.date_input(
    "pilihan periode tanggal",
    values=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("silakan pilih periode tanggal yang valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("tidak ada data penjualan apa periode ini.")
    st.stop()

# Dua metrik utama:omzet dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omzet = f"Rp{data['omzet'].sum():,.0f}".replace(",",".")

kolom1.metric("omzet penjualan",omzet)
kolom2.metric("jumlah penjualan", f"{data['jumlah'].sum()}unit")

# grafik dan tabel penjualan
st.subheader("omzet per hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("rincian penjualan")
st.datafrem(data,hide_index=True)