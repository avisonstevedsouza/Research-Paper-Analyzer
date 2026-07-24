import streamlit as st
import tempfile
import os

from pdf_reader import extract_text_from_pdf
from crew import get_research_crew
from output_manager import save_all_outputs

st.set_page_config(
    page_title="AI Research Paper Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Research Paper Analyzer")
st.write("Upload a research paper PDF and let AI analyze it using multiple CrewAI agents.")

uploaded_file = st.file_uploader(
    "Choose a Research Paper (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF Uploaded Successfully!")

    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        temp_pdf = tmp.name

    if st.button("🚀 Analyze Paper", use_container_width=True):

        try:

            # Read PDF
            with st.spinner("📖 Reading PDF..."):
                paper = extract_text_from_pdf(temp_pdf)

            st.success("PDF Loaded Successfully!")

            # Create Crew
            crew = get_research_crew()

            # Analyze
            with st.spinner("🤖 AI Agents are analyzing the paper..."):

                result = crew.kickoff(
                    inputs={
                        "paper": paper[:1500]     # Increase later if needed
                    }
                )

            # Save TXT + PDF outputs
            save_all_outputs(result)

            st.success("✅ Analysis Completed!")

            st.divider()

            st.subheader("📋 Final Report")

            st.markdown(result.raw)

            st.divider()

            # Download PDF
            pdf_path = "output/final_report.pdf"

            if os.path.exists(pdf_path):
                with open(pdf_path, "rb") as pdf:
                    st.download_button(
                        label="📥 Download PDF Report",
                        data=pdf,
                        file_name="Research_Report.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )

            # Download TXT
            txt_path = "output/final_report.txt"

            if os.path.exists(txt_path):
                with open(txt_path, "r", encoding="utf-8") as txt:
                    st.download_button(
                        label="📄 Download Text Report",
                        data=txt.read(),
                        file_name="Research_Report.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

        except Exception as e:
            st.error(f"❌ Error: {e}")

        finally:
            if os.path.exists(temp_pdf):
                os.remove(temp_pdf)

else:
    st.info("Please upload a PDF research paper to begin.")