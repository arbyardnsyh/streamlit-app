import streamlit as st

st.set_page_config(page_title="Aplikasi Multi-Fitur", layout="centered")

st.title("📌 Aplikasi Multi-Fitur dengan Streamlit")

# Sidebar menu
menu = st.sidebar.selectbox("Pilih Fitur:", 
                            ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# ==============================
# 1. Kalkulator Sederhana
# ==============================
if menu == "Kalkulator":
    st.header("🧮 Kalkulator Sederhana")

    # Input angka
    num1 = st.number_input("Masukkan angka pertama:", value=0.0)
    num2 = st.number_input("Masukkan angka kedua:", value=0.0)

    # Pilih operator
    operator = st.selectbox("Pilih operator:", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "×":
            result = num1 * num2
        elif operator == "÷":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Pembagian dengan nol"
        st.success(f"Hasil: {result}")

# ==============================
# 2. Konversi Suhu
# ==============================
elif menu == "Konversi Suhu":
    st.header("🌡️ Konversi Suhu")

    value = st.number_input("Masukkan nilai suhu:", value=0.0)
    satuan_asal = st.selectbox("Dari satuan:", ["Celcius", "Reamur", "Fahrenheit"])
    satuan_tujuan = st.selectbox("Ke satuan:", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        hasil = None

        # Konversi ke Celcius dulu
        if satuan_asal == "Celcius":
            celcius = value
        elif satuan_asal == "Reamur":
            celcius = value * 5/4
        elif satuan_asal == "Fahrenheit":
            celcius = (value - 32) * 5/9

        # Dari Celcius ke satuan tujuan
        if satuan_tujuan == "Celcius":
            hasil = celcius
        elif satuan_tujuan == "Reamur":
            hasil = celcius * 4/5
        elif satuan_tujuan == "Fahrenheit":
            hasil = (celcius * 9/5) + 32

        st.success(f"Hasil konversi: {hasil:.2f} {satuan_tujuan}")

# ==============================
# 3. Deret Fibonacci
# ==============================
elif menu == "Deret Fibonacci":
    st.header("🔢 Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan Fibonacci:", min_value=1, step=1)

    if st.button("Generate"):
        fib = [0, 1]
        while len(fib) < n:
            fib.append(fib[-1] + fib[-2])
        st.success(f"Deret Fibonacci ({n} bilangan): {fib[:n]}")
