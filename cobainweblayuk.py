import streamlit as st

# =====================================
# KONFIGURASI HALAMAN
# =====================================

st.set_page_config(
    page_title="Kalkulator Gas Ideal",
    page_icon="🧪"
)

# =====================================
# JUDUL
# =====================================

st.title("🧪 Kalkulator Gas Ideal")
st.write("Aplikasi sederhana hukum gas menggunakan Streamlit")

# =====================================
# MENU SIDEBAR
# =====================================

menu = st.sidebar.selectbox(
    "Pilih Menu",
    [
        "Home",
        "Hukum Boyle",
        "Hukum Charles",
        "Hukum Gay-Lussac",
        "Gas Ideal"
    ]
)

# =====================================
# HOME
# =====================================

if menu == "Home":

    st.header("Selamat Datang 👋")

    st.write("""
    Fitur:
    
    ✅ Hukum Boyle  
    ✅ Hukum Charles  
    ✅ Hukum Gay-Lussac  
    ✅ Persamaan Gas Ideal  
    """)

# =====================================
# HUKUM BOYLE
# =====================================

elif menu == "Hukum Boyle":

    st.header("Hukum Boyle")

    st.latex(r"P_1V_1=P_2V_2")

    P1 = st.number_input("P1", value=1.0)
    V1 = st.number_input("V1", value=1.0)
    P2 = st.number_input("P2", value=1.0)

    if st.button("Hitung Volume Akhir"):

        if P2 != 0:

            V2 = (P1 * V1) / P2

            st.success(f"Volume akhir (V2) = {V2:.2f}")

        else:

            st.error("P2 tidak boleh nol")

# =====================================
# HUKUM CHARLES
# =====================================

elif menu == "Hukum Charles":

    st.header("Hukum Charles")

    st.latex(r"\frac{V_1}{T_1}=\frac{V_2}{T_2}")

    V1 = st.number_input("V1 ", value=1.0)
    T1 = st.number_input("T1 (K)", value=273.0)
    T2 = st.number_input("T2 (K)", value=300.0)

    if st.button("Hitung V2"):

        if T1 != 0:

            V2 = (V1 * T2) / T1

            st.success(f"V2 = {V2:.2f}")

        else:

            st.error("T1 tidak boleh nol")

# =====================================
# HUKUM GAY-LUSSAC
# =====================================

elif menu == "Hukum Gay-Lussac":

    st.header("Hukum Gay-Lussac")

    st.latex(r"\frac{P_1}{T_1}=\frac{P_2}{T_2}")

    P1 = st.number_input("P1 ", value=1.0)
    T1 = st.number_input("T1 ", value=273.0)
    T2 = st.number_input("T2 ", value=300.0)

    if st.button("Hitung P2"):

        if T1 != 0:

            P2 = (P1 * T2) / T1

            st.success(f"P2 = {P2:.2f}")

        else:

            st.error("T1 tidak boleh nol")

# =====================================
# GAS IDEAL
# =====================================

elif menu == "Gas Ideal":

    st.header("Persamaan Gas Ideal")

    st.latex(r"PV=nRT")

    P = st.number_input("Tekanan (atm)", value=1.0)
    V = st.number_input("Volume (L)", value=1.0)
    n = st.number_input("Jumlah Mol", value=1.0)

    R = 0.0821

    if st.button("Hitung Suhu"):

        if n != 0:

            T = (P * V) / (n * R)

            st.success(f"Suhu gas = {T:.2f} K")

        else:

            st.error("Mol tidak boleh nol")

# =====================================
# FOOTER
# =====================================

st.markdown("---")
st.caption("Dibuat menggunakan Streamlit")
