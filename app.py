import streamlit as st

# Konfigurasi halaman web
st.set_page_config(
    page_title="Kalkulator IMT / BMI",
    page_icon="⚖️",
    layout="centered"
)

# Judul dan deskripsi
st.title("⚖️ Kalkulator Indeks Massa Tubuh (IMT / BMI)")
st.write("Aplikasi untuk menghitung skor IMT/BMI, kategori kesehatan, dan rentang berat badan ideal Anda.")
st.divider()

# Input pengguna
standar = st.selectbox(
    "Pilih Standar Klasifikasi:",
    ["Kemenkes RI / Asia-Pasifik (Rekomendasi Indonesia)", "WHO Global (Internasional)"]
)

col1, col2 = st.columns(2)
with col1:
    berat = st.number_input("Berat Badan (kg)", min_value=20.0, max_value=300.0, value=60.0, step=0.5)
with col2:
    tinggi = st.number_input("Tinggi Badan (cm)", min_value=100.0, max_value=250.0, value=165.0, step=0.5)

# Tombol hitung
if st.button("Hitung IMT / BMI", type="primary", use_container_width=True):
    tinggi_m = tinggi / 100
    bmi = berat / (tinggi_m ** 2)
    
    # Batas normal sesuai standar yang dipilih
    max_normal = 22.9 if "Kemenkes RI" in standar else 24.9
    bb_ideal_min = 18.5 * (tinggi_m ** 2)
    bb_ideal_max = max_normal * (tinggi_m ** 2)
    
    # Penentuan kategori & saran kesehatan
    if "Kemenkes RI" in standar:
        if bmi < 18.5:
            kategori, warna = "Berat Badan Kurang (Underweight)", "info"
            saran = "Disarankan menambah asupan kalori bergizi seimbang dan latihan kekuatan untuk mencapai berat ideal."
        elif bmi <= 22.9:
            kategori, warna = "Normal (Ideal)", "success"
            saran = "Berat badan Anda berada pada rentang ideal. Pertahankan pola makan sehat dan olahraga rutin."
        elif bmi <= 24.9:
            kategori, warna = "Kelebihan Berat Badan (Overweight)", "warning"
            saran = "Mulai perhatikan porsi makan, kurangi gula/lemak jenuh, dan tingkatkan aktivitas kardio."
        elif bmi <= 29.9:
            kategori, warna = "Obesitas Tingkat I", "error"
            saran = "Risiko kesehatan metabolik meningkat. Disarankan mengatur defisit kalori bertahap dan rutin berolahraga."
        else:
            kategori, warna = "Obesitas Tingkat II", "error"
            saran = "Sangat disarankan berkonsultasi dengan dokter atau ahli gizi untuk program penurunan berat badan yang aman."
    else:
        if bmi < 18.5:
            kategori, warna = "Berat Badan Kurang (Underweight)", "info"
            saran = "Disarankan menambah asupan kalori bergizi seimbang untuk mencapai berat ideal."
        elif bmi <= 24.9:
            kategori, warna = "Normal (Ideal)", "success"
            saran = "Berat badan Anda ideal. Pertahankan gaya hidup aktif dan pola makan seimbang."
        elif bmi <= 29.9:
            kategori, warna = "Kelebihan Berat Badan (Pre-obesitas)", "warning"
            saran = "Disarankan menjaga pola makan dan meningkatkan aktivitas fisik untuk mencegah obesitas."
        else:
            kategori, warna = "Obesitas", "error"
            saran = "Disarankan berkonsultasi dengan tenaga medis untuk rencana pengelolaan berat badan."

    # Menampilkan hasil
    st.divider()
    st.metric(label="Skor IMT / BMI Anda", value=f"{bmi:.1f}")
    
    if warna == "success":
        st.success(f"**Kategori:** {kategori}")
    elif warna == "info":
        st.info(f"**Kategori:** {kategori}")
    elif warna == "warning":
        st.warning(f"**Kategori:** {kategori}")
    else:
        st.error(f"**Kategori:** {kategori}")
        
    st.info(f"🎯 **Rentang Berat Badan Ideal Anda:** `{bb_ideal_min:.1f} kg – {bb_ideal_max:.1f} kg`")
    st.write(f"**Saran Kesehatan:** {saran}")

# Footer
st.divider()
st.caption("⚠️ Catatan: IMT/BMI berlaku untuk orang dewasa (18+ tahun) dan bukan pengganti diagnosis medis. | Tugas PTI 12")
