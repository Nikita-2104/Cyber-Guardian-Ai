import streamlit as st
from analyzer import analyze_security
from log_analyzer import read_logs

st.set_page_config(
    page_title="Cyber Guardian AI",
    page_icon="🛡️"
)

st.title("🛡️ Cyber Guardian AI")
st.write("Your AI Cybersecurity Assistant")

choice = st.selectbox(
    "Select Security Tool",
    [
        "Security Chat",
        "Log Analysis",
        "Phishing Analysis"
    ]
)

if choice == "Security Chat":
    data = st.text_area(
        "Ask your cybersecurity question"
    )

elif choice == "Log Analysis":
    uploaded = st.file_uploader(
        "Upload a security log",
        type=["txt", "log", "csv"]
    )

    data = read_logs(uploaded) if uploaded else ""

else:
    data = st.text_area(
        "Paste suspicious email content"
    )

if st.button("Analyze"):
    if data.strip():
        with st.spinner("Analyzing..."):
            result = analyze_security(data)

        st.subheader("Analysis Result")
        st.write(result)
    else:
        st.warning("Please enter security data.")