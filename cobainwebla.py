import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import time

# =====================================
# CONFIG
# =====================================

st.set_page_config(
    page_title="Kalkulator Gas Ideal",
    page_icon="🧪",
    layout="wide"
)

# =====================================
# TITLE
# =====================================

st.title("🧪 Kalkulator Gas Ideal")
st.write("Aplikasi Interaktif Hukum Gas")

# =====================================
# SIDEBAR
# =====================================

menu = st.sidebar.selectbox(
    "Pilih Menu",
    [
        "Home",
        "Kalkulator Gas",
        "Animasi Gas",
        "Grafik"
    ]
)

# =====================================
# HOME
# =====================================

if menu == "Home":

    st.header("Selamat Datang")

    st.write("""
    Fitur aplikasi:
    
    ✅ Kalkulator Hukum Gas  
    ✅ Simulasi Gas  
    ✅ Grafik Interaktif  
    """)

# =====================================
# KALKULATOR
# =====================================

elif menu == "Kalkulator Gas":

    hukum = st.selectbox(
        "Pilih Hukum",
        [
            "Boyle",
            "Charles",
            "Gay-Lussac",
            "Gas Ideal"
        ]
    )

    # =====================================
    # BOYLE
    # =====================================

    if hukum == "Boyle":

        st.latex(r"P_1V_1=P_2V_2")

        P1 = st.number_input("P1", 1.0)
        V1 = st.number_input("V1", 1.0)
        P2 = st.number_input("P2", 1.0)

        if st.button("Hitung"):

            if P2 != 0:

                V2 = (P1 * V1) / P2

                st.success(f"V2 = {V2:.2f}")

    # =====================================
    # CHARLES
    # =====================================

    elif hukum == "Charles":

        st.latex(r"\frac{V_1}{T_1}=\frac{V_2}{T_2}")

        V1 = st.number_input("V1 ", 1.0)
        T1 = st.number_input("T1", 273.0)
        T2 = st.number_input("T2", 300.0)

        if st.button("Hitung "):

            if T1 != 0:

                V2 = (V1 * T2) / T1

                st.success(f"V2 = {V2:.2f}")

    # =====================================
    # GAY LUSSAC
    # =====================================

    elif hukum == "Gay-Lussac":

        st.latex(r"\frac{P_1}{T_1}=\frac{P_2}{T_2}")

        P1 = st.number_input("P1 ", 1.0)
        T1 = st.number_input("T1 ", 273.0)
        T2 = st.number_input("T2 ", 300.0)

        if st.button("Hitung  "):

            if T1 != 0:

                P2 = (P1 * T2) / T1

                st.success(f"P2 = {P2:.2f}")

    # =====================================
    # GAS IDEAL
    # =====================================

    elif hukum == "Gas Ideal":

        st.latex(r"PV=nRT")

        P = st.number_input("Tekanan", 1.0)
        V = st.number_input("Volume", 1.0)
        n = st.number_input("Mol", 1.0)

        R = 0.0821

        if st.button("Hitung Suhu"):

            if n != 0:

                T = (P * V) / (n * R)

                st.success(f"Suhu = {T:.2f} K")

# =====================================
# ANIMASI
# =====================================

elif menu == "Animasi Gas":

    st.header("Simulasi Partikel Gas")

    if st.button("Mulai Simulasi"):

        progress = st.progress(0)

        for i in range(100):

            time.sleep(0.01)

            progress.progress(i + 1)

        x = np.random.uniform(0.4, 0.6, 60)
        y = np.random.uniform(0, 1, 60)

        fig = go.Figure()

        fig.add_shape(
            type="rect",
            x0=0.35,
            y0=0,
            x1=0.65,
            y1=1,
            line=dict(width=3)
        )

        fig.add_trace(
            go.Scatter(
                x=x,
                y=y,
                mode="markers",
                marker=dict(size=10)
            )
        )

        fig.update_layout(
            title="Animasi Gas",
            width=500,
            height=600,
            showlegend=False
        )

        st.plotly_chart(fig)

# =====================================
# GRAFIK
# =====================================

elif menu == "Grafik":

    pilihan = st.selectbox(
        "Pilih Grafik",
        [
            "Tekanan vs Volume",
            "Volume vs Suhu"
        ]
    )

    # =====================================
    # P VS V
    # =====================================

    if pilihan == "Tekanan vs Volume":

        V = np.linspace(1, 10, 50)
        P = 10 / V

        df = pd.DataFrame({
            "Volume": V,
            "Tekanan": P
        })

        fig = px.line(
            df,
            x="Volume",
            y="Tekanan",
            title="Grafik Boyle"
        )

        st.plotly_chart(fig)

    # =====================================
    # V VS T
    # =====================================

    elif pilihan == "Volume vs Suhu":

        T = np.linspace(200, 500, 50)
        V = T / 100

        df = pd.DataFrame({
            "Suhu": T,
            "Volume": V
        })

        fig = px.line(
            df,
            x="Suhu",
            y="Volume",
            title="Grafik Charles"
        )

        st.plotly_chart(fig)

# =====================================
# FOOTER
# =====================================

st.markdown("---")
st.caption("Dibuat dengan Streamlit")
