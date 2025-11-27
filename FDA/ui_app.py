import streamlit as st
import requests
import time

# Backend API URL
API_URL = "http://127.0.0.1:8000"

# Streamlit Page Setup
st.set_page_config(
    page_title="📊 Financial Document Analyzer",
    page_icon="💰",
    layout="wide"
)

# App Title
st.title("💰 Financial Document Analyzer")
st.write("Analyze financial PDFs using AI-powered multi-agent system (CrewAI + Llama 3).")

# Upload PDF
uploaded_file = st.file_uploader("📄 Upload your financial report (PDF)", type=["pdf"])
query = st.text_input("Optional Query (e.g., 'Summarize key insights or risk factors')")

# Trigger Button
if st.button("🚀 Start Analysis"):
    if uploaded_file:
        files = {"file": uploaded_file.getvalue()}
        params = {"query": query}

        with st.spinner("Uploading file and starting analysis..."):
            try:
                res = requests.post(f"{API_URL}/analyze", files={"file": uploaded_file}, params=params)
                if res.status_code == 202:
                    job_id = res.json()["job_id"]
                    st.success(f"✅ Analysis started successfully! Job ID: `{job_id}`")

                    progress = st.empty()
                    result_box = st.empty()

                    while True:
                        time.sleep(2)
                        status_res = requests.get(f"{API_URL}/results/{job_id}")
                        if status_res.status_code == 200:
                            data = status_res.json()
                            if data["status"] == "completed":
                                progress.empty()
                                st.success("🎯 Analysis completed successfully!")
                                result_box.subheader("📈 Financial Analysis Result:")
                                st.markdown(f"```\n{data['result']}\n```")
                                break
                            else:
                                progress.info(f"⏳ Current Status: {data['status']} ... please wait")
                        else:
                            st.error("⚠️ Error fetching analysis result.")
                            break
                else:
                    st.error("❌ Failed to start analysis.")
            except Exception as e:
                st.error(f"💥 Error: {e}")
    else:
        st.warning("Please upload a PDF first before analyzing.")
