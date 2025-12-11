import streamlit as st

st.title("Formulir Pendaftaran Simple")

with st.form("form simple"):
    st.write("Tolong Isi Form Di Bawah")

    nama = st.text_input("Nama:")
    umur = st.text_input("Umur:")
    alamat = st.text_input("Alamat:")
    kerja = st.selectbox("Pekerjaan:", ["Mekanik", "Dokter", "Seniman", "Pelajar", "Lainnya"])

    submit = st.form_submit_button("Kirim Form")

    if submit:
        st.write(f"Terimakasih {nama} Telah Mengisi Form")
        st.write(f"Nama: {nama}")
        st.write(f"Umur: {umur}")
        st.write(f"Alamat: {alamat}")
        st.write(f"Pekerjaan: {kerja}")