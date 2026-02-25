import streamlit as st
import time

st.set_page_config(page_title="For Nisha Mam 👑", layout="centered")

# -------------------- CSS (Same Purple + Golden Theme) --------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #2c003e, #4b006e);
    color: gold;
    text-align: center;
}

.title {
    font-size: 45px;
    font-weight: bold;
    text-shadow: 0 0 20px gold;
    margin-top: 40px;
}

.message {
    font-size: 22px;
    margin-top: 30px;
    background: rgba(255, 215, 0, 0.08);
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
}

.stButton>button {
    background-color: gold;
    color: purple;
    border-radius: 30px;
    font-size: 18px;
    padding: 10px 25px;
    box-shadow: 0 0 15px gold;
    transition: 0.3s;
}

.stButton>button:hover {
    background-color: white;
    transform: scale(1.1);
}

</style>
""", unsafe_allow_html=True)

# -------------------- Typewriter Function --------------------
def typewriter(text):
    placeholder = st.empty()
    typed = ""
    for char in text:
        typed += char
        placeholder.markdown(f'<div class="message">{typed}</div>', unsafe_allow_html=True)
        time.sleep(0.03)

# -------------------- Session State --------------------
if "page" not in st.session_state:
    st.session_state.page = 1

# ==================== PAGE 1 (Password Page) ====================
if st.session_state.page == 1:
    st.markdown('<div class="title">🔐 Enter Password</div>', unsafe_allow_html=True)

    password = st.text_input("Enter Password", type="password")

    if password == "Guri@780":
        if st.button("Accessed 👑"):
            welcome_text = """Welcome to Nisha Mam 💜  
Thahada bahut bahut dhanwaad tusi website open kiti."""
            typewriter(welcome_text)

            if st.button("Next 👑"):
                st.session_state.page = 2
                st.rerun()

# ==================== PAGE 2 ====================
elif st.session_state.page == 2:
    st.markdown('<div class="title">Thankyou Nisha Mam 👑</div>', unsafe_allow_html=True)

    message = """Nisha Mam, tusi sirf teacher nahi ho... tusi saade layi inspiration ho. 💜  

Tuhada support, tuhadi guidance te tuhadi smile hamesha yaad rahegi.  

Asi hamesha thankful rahange ke sanu tuhade vargi Mam mili."""
    typewriter(message)

    if st.button("Next Page 👑"):
        st.session_state.page = 3
        st.rerun()

# ==================== PAGE 3 ====================
elif st.session_state.page == 3:
    st.markdown('<div class="title">Sorry To Nisha Mam 💜</div>', unsafe_allow_html=True)

    sorry_msg = """Je kade asi galti kiti hove, ya tuhanu hurt kita hove,  
tan dilon maafi chahunde haan Mam.  

Tusi sade layi hamesha special rahoge."""
    typewriter(sorry_msg)

    if st.button("Next 👑"):
        st.session_state.page = 4
        st.rerun()

# ==================== PAGE 4 ====================
elif st.session_state.page == 4:
    st.markdown('<div class="title">We Will Always Miss You Mam 💐</div>', unsafe_allow_html=True)

    miss_msg = """Tuhadi kami hamesha mehsoos hovegi.  

Classroom di har seat, har lecture, har muskaan  
sanu tuhadi yaad dilaayegi. 💜  

We will always respect you, remember you,  
and miss you from the bottom of our hearts."""
    typewriter(miss_msg)
