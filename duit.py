import streamlit as st
from PIL import Image

# Tajuk aplikasi
st.title("💰 Latihan Kira Jumlah dan Duit - Pendidikan Khas")

st.write("Masukkan harga setiap barang yang pelanggan nak beli:")

# Input harga barang
barang1 = st.number_input("Harga Barang 1 (RM)", min_value=0.0, step=0.1)
barang2 = st.number_input("Harga Barang 2 (RM)", min_value=0.0, step=0.1)
barang3 = st.number_input("Harga Barang 3 (RM)", min_value=0.0, step=0.1)

# Kira jumlah
total = barang1 + barang2 + barang3

if st.button("Kira Jumlah"):
    st.success(f"Jumlah Harga: RM {total:.2f}")

    # Tunjuk duit yang perlu dibayar
    st.write("### Duit yang perlu diberi:")

    nilai = [100, 50, 20, 10, 5, 1]
    baki = int(total)
    for n in nilai:
        bil = baki // n
        baki = baki % n
        if bil > 0:
            st.image(f"https://raw.githubusercontent.com/hantian123/malaysia-currency-images/main/{n}.jpg", 
                     caption=f"{bil} x RM{n}", width=100)

    sen = round((total - int(total)) * 100)
    if sen > 0:
        st.write(f"**Sen:** {sen} sen")

st.write("💡 Masukkan harga dan tekan butang 'Kira Jumlah' untuk lihat jumlah serta duit sebenar.")
