import streamlit as st
import google.generativeai as genai

# Page Configuration - Browser tab par Finder dikhega
st.set_page_config(page_title="Finder AI", page_icon="🔍")

# UI Styling (Thoda professional look dene ke liye)
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stTitle {
        color: #2e4053;
        font-family: 'Helvetica';
    }
    </style>
    """, unsafe_allow_html=True)

# App ka Title aur Header
st.title("🔍 Finder AI")
st.caption("Aapka apna smart assistant jo har sawal ka jawab dhundh nikalega.")

# --- API Configuration ---
# Google AI Studio se mili API key yahan dalein
API_KEY = "YOUR_GOOGLE_API_KEY_HERE"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-pro')

# Chat history ko initialize karna
if "messages" not in st.session_state:
    st.session_state.messages = []

# Purani chats screen par dikhana
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User se input lena
if prompt := st.chat_input("Finder se kuch bhi puchiye..."):
    # User ka message save aur display karna
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI (Finder) ka response generate karna
    with st.chat_message("assistant"):
        with st.spinner("Finder soch raha hai..."):
            try:
                response = model.generate_content(prompt)
                full_response = response.text
                st.markdown(full_response)
                # Assistant ka message save karna
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Oh! Kuch error aaya: {e}")
