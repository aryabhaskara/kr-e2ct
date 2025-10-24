import streamlit as st
from streamlit_option_menu import option_menu

st.title("Electrochemical Energy Conversion Technology Research Group")
st.write(
    "Kelompok Riset Konversi Energi Elektrokimia - Pusat Riset Teknologi Konversi Energi.")
st.write(
    "Organisasi Riset Energi dan Manufaktur - Badan Riset dan Inovasi Nasional"
)

hide_fork_me = """
    <style>
    .stApp > header {
        visibility: hidden;
    }
    </style>
"""
st.markdown(hide_fork_me, unsafe_allow_html=True)
BRIN = "images/brin.png"
Axis = "images/"
with st.sidebar:
    st.image(BRIN, caption=None, use_container_width=False)
    selected = option_menu(
        menu_title="Menu Utama",
        options=["Beranda","Kerangka Kerja","Teori","Eksperimen","Algoritma","Spesifikasi ML","Prediksi (Ganda)","Prediksi (Tunggal)","Obrolan","Kontak","Lokasi"],
        icons=["house","window","book","pencil","boxes","cpu","bullseye","check2-circle","chat","envelope","pin"],
        menu_icon="cast",
        default_index=0,
    )