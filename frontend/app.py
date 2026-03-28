import streamlit as st
import requests

st.title("🎥 Smart Video Assistant")


video_url = st.text_input("Enter YouTube URL")

if st.button("Process Video"):
    if video_url:
        with st.spinner("Processing video..."):
            res = requests.post(
                "http://127.0.0.1:8000/process",
                json={"url": video_url}
            )

        if res.status_code == 200:
            data = res.json()
            st.session_state["transcript"] = data["transcript"]
            st.success("Transcript Ready ✅")
        else:
            st.error(f"Error: {res.text}")
    else:
        st.error("Please enter a valid URL")



if "transcript" in st.session_state:
    st.subheader("📄 Transcript Preview")
    st.text_area("Transcript", st.session_state["transcript"][:1000], height=200)



question = st.text_input("Ask a question")

if st.button("Get Answer"):
    if question:
        with st.spinner("Generating answer..."):
            res = requests.post(
                "http://127.0.0.1:8000/ask",
                json={
                    "question": question,
                    "context": st.session_state.get("transcript", "")
                }
            )

        if res.status_code == 200:
            st.subheader("🤖 Answer")
            st.write(res.json()["answer"])
        else:
            st.error(f"Error: {res.text}")
    else:
        st.error("Please enter a question")