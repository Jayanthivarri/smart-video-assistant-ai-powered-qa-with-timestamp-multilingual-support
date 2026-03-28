import streamlit as st
import requests
import os

backend_url = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")


headers = {}
if "token" in st.session_state:
    headers = {
        "Authorization": f"Bearer {st.session_state['token']}"
    }
st.set_page_config(page_title="Smart Video Assistant", layout="wide")

st.markdown("""
<style>
.card {
    padding: 15px;
    border-radius: 12px;
    background-color: #1e1e2f;
    margin-bottom: 10px;
}
.stButton>button {
    border-radius: 10px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("⚙️ Controls")

    st.subheader("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        res = requests.post(
            f"{backend_url}/login",
            json={"username": username, "password": password}
        )

        if res.status_code == 200:
            st.session_state["token"] = res.json()["access_token"]
            st.success("Login successful ✅")
        else:
            st.error("Invalid credentials ❌")

    if "token" not in st.session_state:
        st.warning("Login required 🔐")

    st.divider()

    st.subheader("🎬 Video")
    video_url = st.text_input("YouTube URL")

    if st.button("Process Video"):
        if video_url:
            with st.spinner("Processing... ⏳"):
                res = requests.post(
                    f"{backend_url}/process",
                    json={"url": video_url},headers=headers
                )

            if res.status_code == 200:
                st.session_state["transcript"] = res.json()["transcript"]
                st.success("Transcript ready ✅")
            else:
                st.error("Error ❌")

st.title("🎥 Smart Video Assistant")


if "video_url" not in st.session_state:
    st.session_state["video_url"] = ""

if video_url:
    st.session_state["video_url"] = video_url
    st.video(video_url)


if "transcript" in st.session_state:
    st.markdown("### 📄 Transcript")
    st.markdown(
         f"""
    <div style='
        padding:15px;
        border-radius:12px;
        background-color:#1e1e2f;
        color:white;
        font-size:14px;
        line-height:1.6;
    '>
    {st.session_state['transcript'][:800]}
    </div>
    """,
        unsafe_allow_html=True
    )

st.markdown("### 💬 Ask Questions")

if "chat" not in st.session_state:
    st.session_state["chat"] = []

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state["chat"].append(("user", user_input))

    with st.spinner("Thinking... 🤖"):
        res = requests.post(
            f"{backend_url}/ask",
            json={
                "question": user_input,
                "context": st.session_state.get("transcript", "")
            }, headers=headers
        )

        if res.status_code == 200:
            answer = res.json()["answer"]
        else:
            answer = "Error"

    st.session_state["chat"].append(("bot", answer))


for role, msg in st.session_state["chat"]:
    if role == "user":
        with st.chat_message("user"):
            st.write(msg)
    else:
        with st.chat_message("assistant"):
            st.write(msg)