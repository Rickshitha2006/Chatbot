import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI CHATBOT", page_icon="🤖", layout="wide")

# ---- Custom Styling ----
st.markdown("""
<style>
body {
    background-color: #0f172a;
}

.main-title {
    text-align:center;
    font-size:45px;
    font-weight:bold;
    color:#4ade80;
}

.sub-title{
    text-align:center;
    color:gray;
    margin-bottom:30px;
}

.stChatMessage {
    border-radius:15px;
    padding:10px;
}

footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---- Title ----
st.markdown('<p class="main-title">🧠 AI Assistant</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Done By Rickshitha</p>', unsafe_allow_html=True)

# ---- Sidebar ----
with st.sidebar:
    st.title("⚙️ Settings")
    st.write("AI Model: **LLaMA 3.1**")
    st.divider()
    st.info("💡 Ask anything!")

# 🔐 Secure API Key from Streamlit Secrets
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=GROQ_API_KEY)

# ---- Chat History ----
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---- Display Chat History ----
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---- User Input ----
if prompt := st.chat_input("💬 Type your message..."):

    user_message = {
        "role": "user",
        "content": prompt
    }

    st.session_state.messages.append(user_message)

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=st.session_state.messages,
            temperature=1,
            max_tokens=256
        )

        response = completion.choices[0].message.content

        with st.chat_message("assistant"):
            st.markdown(response)

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )

    except Exception as e:
        st.error(f"Error: {e}")
