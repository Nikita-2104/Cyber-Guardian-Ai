import os
import requests
import streamlit as st

from analyzer import analyze_security
from log_analyzer import read_logs


# =====================================
# CYBER GUARDIAN AI - STREAMLIT APP
# =====================================

st.set_page_config(
    page_title="Cyber Guardian AI",
    page_icon="🛡️"
)

st.title("🛡️ Cyber Guardian AI")
st.write("Your AI Cybersecurity Assistant")


# =====================================
# N8N CONFIGURATION
# =====================================

N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")


# =====================================
# SECURITY TOOL SELECTION
# =====================================

choice = st.selectbox(
    "Select Security Tool",
    [
        "Security Chat",
        "Log Analysis",
        "Phishing Analysis"
    ]
)


# =====================================
# SECURITY CHAT
# =====================================

if choice == "Security Chat":

    data = st.text_area(
        "Ask your cybersecurity question"
    )


# =====================================
# LOG ANALYSIS
# =====================================

elif choice == "Log Analysis":

    uploaded = st.file_uploader(
        "Upload a security log",
        type=["txt", "log", "csv"]
    )

    data = read_logs(uploaded) if uploaded else ""


# =====================================
# PHISHING ANALYSIS
# =====================================

else:

    data = st.text_area(
        "Paste suspicious email content"
    )


# =====================================
# ANALYZE BUTTON
# =====================================

if st.button("Analyze"):

    if data and str(data).strip():

        with st.spinner("Analyzing security data..."):

            try:

                # Analyze using existing Gemini analyzer
                result = analyze_security(data)

                st.subheader("Analysis Result")
                st.write(result)

                # Send only phishing results to n8n
                if choice == "Phishing Analysis":

                    st.subheader("n8n Integration")

                    if not N8N_WEBHOOK_URL:

                        st.error(
                            "N8N_WEBHOOK_URL is not configured."
                        )

                    else:

                        payload = {
                            "feature": "Phishing Analysis",
                            "email_content": str(data),
                            "analysis_result": (
                                result if isinstance(
                                    result, (dict, list, str,
                                             int, float, bool)
                                ) or result is None
                                else str(result)
                            )
                        }

                        try:

                            response = requests.post(
                                N8N_WEBHOOK_URL,
                                json=payload,
                                timeout=30
                            )

                            response.raise_for_status()

                            st.success(
                                "Successfully connected to n8n!"
                            )

                            st.write(
                                "Webhook Status:",
                                response.status_code
                            )

                        except requests.exceptions.RequestException as error:

                            st.error(
                                f"Failed to send data to n8n: {error}"
                            )

            except Exception as error:

                st.error(
                    f"Analysis failed: {error}"
                )

    else:

        st.warning(
            "Please enter security data."
        )