import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd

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
        options=["Beranda","Tentang","Kerjasama","Eksperimen","Obrolan","Anggota","Lokasi"],
        icons=["house","window","book","pencil","boxes","chat","envelope","pin"],
        menu_icon="cast",
        default_index=0,
    )
if selected == "Anggota":
    pegawai = {
        "No": [1, 2, 3, 4, 5, 6, 7, 8, 9],
        "Nama": [
            "Oka Pradipta Arjasa Putra",
            "Deni Shidqi Khaerudini",
            "Wargiatoro Prabowo",
            "Trisno Anggoro",
            "Arga Febriantoni",
            "Frendy Rian Saputro",
            "Arya Bhaskara Adiprabowo",
            "Bambang Muharto",
            "Sekar Kumala Desi"
        ],
        "NIP": [
            "198002272008011000",
            "198006142005021000",
            "198305062009011000",
            "198311082009112000",
            "198602202010112000",
            "199102122015031000",
            "199105112018011004",
            "199406192018011000",
            "199312232019022000"
        ],
        "Background Pendidikan Terakhir": [
            "S3 - Chemical Engineering, University of Manchester, UK",
            "S3 - Energy Conversion Engineering, Graduate School of Science and Technology, Hirosaki University, Japan",
            "S1 - Mechanical Engineering, Universitas Lampung, Indonesia",
            "S2 - Mechanical Engineering, Universitas Indonesia, Indonesia",
            "S1 - Mechanical Engineering, Universitas Andalas, Indonesia",
            "S1 - Mechanical Engineering, Universitas Indonesia, Indonesia",
            "S2 - Advanced Control and Systems Engineering, University of Sheffield, UK",
            "S2 - Embedded Systems, University of Twente, Netherland",
            "S2 - Sustainable Energy Technology, TU Delft, Netherland"
        ],
        "Tahun Lulus": [2020, 2011, 2006, 2016, 2010, 2013, 2023, 2025, 2025],
        "Kepakaran": ["Konversi Energi"] * 9,
        "Jabatan Fungsional": [
            "Penelaah Teknis Kebijakan",
            "Peneliti Ahli Utama",
            "Perekayasa Ahli Muda",
            "Perekayasa Ahli Muda",
            "Perekayasa Ahli Pertama",
            "Perekayasa Ahli Muda",
            "Perekayasa Ahli Pertama",
            "Perekayasa Ahli Pertama",
            "Perekayasa Ahli Pertama"
        ]
    }
    pegawai = pd.DataFrame(pegawai)
if selected == "Obrolan":
    with st.chat_message("ai",avatar=":material/robot:"):
        st.write("Halo! Ada yang bisa dibantu? 👋")
        prompt = st.chat_input("Say something") 
        if prompt:
            st.write(f"User has sent the following prompt: {prompt}")
if selected == "Lokasi":
    col3, col4 = st.columns(2)
    with col3:
        st.title("Kontak Kami :")
        st.write("Kelompok Riset Teknologi Konversi Energi Elektrokimia - Pusat Riset Teknologi Konversi Energi")
        st.write("Gedung Energi 625, Kawasan Puspiptek Setu Serpong, Muncul, Kec. Setu, Kota Tangerang Selatan, Banten 15314")
        st.write("https://brin.go.id/orem/pusat-riset-konversi-dan-konservasi-energi/page/kontak-pusat-riset-konversi-dan-konservasi-energi")
        PTSEIK = "images/ptseik.jpeg"
        st.image(PTSEIK, caption="Laboratorium PRKKE-BRIN", use_container_width=True)
    with col4:
        puspiptek = pd.DataFrame({
            'lat': [-6.35864],
            'lon': [106.66618]
                })
        view_state = pdk.ViewState(
            latitude=puspiptek['lat'][0],
            longitude=puspiptek['lon'][0],
            zoom=17,  
            pitch=0
            )
        layer = pdk.Layer(
            'ScatterplotLayer',
            data=puspiptek,
            get_position='[lon, lat]',
            get_radius=5,
            get_color=[255, 0, 0],
            pickable=True
            )
        map_deck = pdk.Deck(
            layers=[layer],
            initial_view_state=view_state
            )
        st.pydeck_chart(map_deck)