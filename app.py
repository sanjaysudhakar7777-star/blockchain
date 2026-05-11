# Secure Digital Identity Ecosystem — Streamlit UI Design

## app.py


import streamlit as st
import hashlib
import pandas as pd
from cryptography.fernet import Fernet
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Secure Digital Identity Ecosystem",
    page_icon="🔐",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #020024, #090979, #000428);
    color: white;
}

.main-title {
    font-size: 50px;
    font-weight: bold;
    color: white;
}

.sub-title {
    font-size: 22px;
    color: #d1d1ff;
}

.card {
    background-color: rgba(255,255,255,0.05);
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.5);
}

.stButton>button {
    background: linear-gradient(to right, #6a11cb, #2575fc);
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    border: none;
    font-size: 16px;
    font-weight: bold;
}

.stTextInput>div>div>input {
    background-color: #0d0d2b;
    color: white;
    border-radius: 8px;
}

.navbar {
    background-color: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: white;
    margin-top: 50px;
    font-size: 14px;
}

.success-box {
    background-color: rgba(0,255,0,0.1);
    padding: 20px;
    border-radius: 10px;
    border: 1px solid lime;
}

</style>
""", unsafe_allow_html=True)

# ---------------- ENCRYPTION ----------------
key = Fernet.generate_key()
cipher = Fernet(key)

# ---------------- SESSION STORAGE ----------------
if 'records' not in st.session_state:
    st.session_state.records = []

# ---------------- NAVIGATION ----------------
menu = st.sidebar.radio(
    "Navigation",
    ["Home", "Register", "Verify", "Blockchain"]
)

# ---------------- HOME ----------------
if menu == "Home":

    col1, col2 = st.columns([1,1])

    with col1:
        st.markdown('<div class="main-title">Secure Digital<br>Identity Ecosystem</div>', unsafe_allow_html=True)

        st.markdown(
            '<div class="sub-title">Using Blockchain & Privacy-Preserving Techniques for Citizens</div>',
            unsafe_allow_html=True
        )

        st.write("")

        st.write(
            "Our system ensures secure storage, privacy, and verification of digital identities using blockchain technology."
        )

        st.write("")

        st.button("Get Started")

    with col2:
        st.image(
            "https://cdn-icons-png.flaticon.com/512/2092/2092663.png",
            width=350
        )

# ---------------- REGISTER ----------------
elif menu == "Register":

    st.markdown("<h1 style='text-align:center;'>Citizen Registration</h1>", unsafe_allow_html=True)

    with st.container():

        st.markdown('<div class="card">', unsafe_allow_html=True)

        name = st.text_input("Name")
        aadhaar = st.text_input("Aadhaar Number")

        if st.button("Register Securely"):

            identity_hash = hashlib.sha256(aadhaar.encode()).hexdigest()

            encrypted_data = cipher.encrypt(aadhaar.encode()).decode()

            record = {
                "Block ID": len(st.session_state.records) + 1,
                "Citizen Name": name,
                "Hash": identity_hash,
                "Encrypted": encrypted_data,
                "Timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }

            st.session_state.records.append(record)

            st.success("Registration Successful!")

            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.write("### Blockchain Hash:")
            st.code(identity_hash)

            st.write("### Encrypted Data:")
            st.code(encrypted_data)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- VERIFY ----------------
elif menu == "Verify":

    st.markdown("<h1 style='text-align:center;'>Identity Verification</h1>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)

    verify_aadhaar = st.text_input("Enter Aadhaar Number")

    if st.button("Verify Identity"):

        verify_hash = hashlib.sha256(verify_aadhaar.encode()).hexdigest()

        found = False

        for rec in st.session_state.records:
            if rec["Hash"] == verify_hash:
                found = True
                break

        if found:
            st.success("Identity Verification Successful!")
            st.write("The provided Aadhaar number is valid and registered.")
        else:
            st.error("Identity Not Found")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- BLOCKCHAIN ----------------
elif menu == "Blockchain":

    st.title("Blockchain Records")

    if len(st.session_state.records) > 0:

        df = pd.DataFrame(st.session_state.records)

        st.dataframe(df, use_container_width=True)

    else:
        st.warning("No Blockchain Records Found")

# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">© 2026 Secure Digital Identity Ecosystem. All rights reserved.</div>',
    unsafe_allow_html=True
)


