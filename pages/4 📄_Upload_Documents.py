# import streamlit as st

# def load_css():
#     with open("assets/style.css") as f:
#         st.markdown(
#             f"<style>{f.read()}</style>",
#             unsafe_allow_html=True
#         )

# load_css()

# # ---------------------------------------------------
# # Page Title
# # ---------------------------------------------------

# st.title("📄 Upload Medical Reference Documents")
# st.warning("""
# Only verified medical reference documents should be uploaded.
# """)

# st.write("""
# Upload verified **medical PDF documents** that will be used by the AI Health Symptom Assistant.

# These documents will later be processed by the RAG system to answer users' questions accurately.
# """)

# st.divider()

# # ---------------------------------------------------
# # File Upload
# # ---------------------------------------------------

# uploaded_files = st.file_uploader(
#     "Choose one or more PDF files",
#     type=["pdf"],
#     accept_multiple_files=True
# )

# st.divider()

# # ---------------------------------------------------
# # Display Uploaded Files
# # ---------------------------------------------------

# st.subheader("📂 Uploaded Documents")

# if uploaded_files:

#     st.success(f"✅ {len(uploaded_files)} document(s) uploaded successfully.")

#     for file in uploaded_files:

#         st.info(f"""
# 📄 **File Name:** {file.name}

# 📦 **File Size:** {round(file.size/1024,2)} KB

# 📁 **File Type:** PDF
# """)

# else:

#     st.warning("No documents uploaded yet.")

# st.divider()

# st.success("📚 Uploaded documents will later be processed by the RAG backend.")

# st.markdown("---")
# st.caption(
#     "© 2026 AI Health Symptom Information Assistant | Version 1.0"
# )

import streamlit as st
import os
from pathlib import Path

# ==========================================================
# Load CSS
# ==========================================================

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

with st.sidebar:

    st.image("assets/logo.png", width=120)

    st.markdown("""
    <div style="text-align:center;">
        <h2 style="color:#0056b3;margin-bottom:0;">
            AI Health Symptom
        </h2>
        <h2 style="color:#0056b3;margin-top:0;">
            Information Assistant
        </h2>
        <p style="color:gray;">
            Version 1.0
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

# ==========================================================
# Upload Folder
# ==========================================================

UPLOAD_FOLDER = "uploads"
Path(UPLOAD_FOLDER).mkdir(exist_ok=True)

# ==========================================================
# Dashboard Header
# ==========================================================

st.markdown("""
<div class="dashboard-header">
<h1>📄 Upload Medical Reference Documents</h1>
<p>
Upload verified medical documents that will be used by the
AI Health Symptom Information Assistant as its knowledge base.
</p>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# Information
# ==========================================================

st.markdown("""
<div class="info-card">

<h3>📚 Supported Documents</h3>

Only trusted medical reference documents should be uploaded.

Supported formats:

• PDF (.pdf)

• Microsoft Word (.docx)

• Text Files (.txt)

These files will later be processed by the
Retrieval Augmented Generation (RAG) pipeline.

</div>
""", unsafe_allow_html=True)

# ==========================================================
# File Upload
# ==========================================================

uploaded_files = st.file_uploader(
    "Choose Medical Documents",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

st.write("")

# ==========================================================
# Save Files
# ==========================================================

if uploaded_files:

    saved_files = 0

    for file in uploaded_files:

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.name
        )

        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

        saved_files += 1

    st.success(f"✅ {saved_files} document(s) uploaded successfully.")

    st.write("")

    st.subheader("📂 Uploaded Documents")

    for file in uploaded_files:

        col1, col2 = st.columns([4,1])

        with col1:

            st.markdown(f"""
<div class="card">

### 📄 {file.name}

**Type:** {file.type}

**Size:** {round(file.size/1024,2)} KB

</div>
""", unsafe_allow_html=True)

        with col2:

            st.metric(
                "Status",
                "Saved"
            )

else:

    st.warning("No documents uploaded yet.")

# ==========================================================
# Statistics
# ==========================================================

st.write("")

st.subheader("📊 Upload Statistics")

col1, col2, col3 = st.columns(3)

uploaded_count = len(uploaded_files) if uploaded_files else 0

with col1:
    st.metric(
        "Uploaded Files",
        uploaded_count
    )

with col2:
    st.metric(
        "Supported Formats",
        "3"
    )

with col3:
    st.metric(
        "Storage Folder",
        "uploads/"
    )

# ==========================================================
# Next Step
# ==========================================================

st.write("")

st.markdown("""
<div class="success-card">

<h3>🚀 Next Step</h3>

After uploading documents, Member 2's RAG backend will:

<ul>

<li>Read uploaded files</li>

<li>Extract text</li>

<li>Split text into chunks</li>

<li>Create embeddings using Sentence Transformers</li>

<li>Store embeddings in FAISS</li>

<li>Use Google Gemini to answer user questions</li>

</ul>

</div>
""", unsafe_allow_html=True)

# ==========================================================
# Medical Disclaimer
# ==========================================================

st.markdown("""
<div class="warning-card">

<h3>⚠ Medical Disclaimer</h3>

Only upload verified medical reference documents.

The AI assistant provides educational information only.

It does NOT replace professional medical advice.

</div>
""", unsafe_allow_html=True)

# ==========================================================
# Footer
# ==========================================================

st.markdown("""
<div class="custom-footer">

© 2026 AI Health Symptom Information Assistant

Built with Streamlit • FAISS • Sentence Transformers • Google Gemini

</div>
""", unsafe_allow_html=True)