# import streamlit as st

# # ----------------------------------------------------
# # Load CSS
# # ----------------------------------------------------

# def load_css():
#     with open("assets/style.css") as f:
#         st.markdown(
#             f"<style>{f.read()}</style>",
#             unsafe_allow_html=True
#         )

# load_css()

# # ----------------------------------------------------
# # Home Page
# # ----------------------------------------------------

# st.title("🏠 Dashboard")

# st.success("""
# ## 👋 Welcome!

# Welcome to the **AI Health Symptom Information Assistant**.

# This application helps users understand **general health symptoms**
# using **Retrieval Augmented Generation (RAG)** and **verified medical
# reference documents**.

# Navigate using the sidebar to explore the different features of the application.
# """)

# st.markdown("---")

# # ----------------------------------------------------
# # Project Features
# # ----------------------------------------------------

# st.subheader("✨ Project Features")

# col1, col2 = st.columns(2)

# with col1:

#     st.info("""
# ### 🩺 Symptom Checker

# Enter your symptoms and receive AI-powered health information based on verified medical references.
# """)

#     st.info("""
# ### 📄 Upload Documents

# Upload trusted medical PDF documents to build the application's knowledge base.
# """)

# with col2:

#     st.info("""
# ### 💬 Chat History

# View previous conversations and revisit earlier symptom analyses.
# """)

#     st.info("""
# ### 🤖 RAG Powered

# Uses Retrieval Augmented Generation (RAG) to provide grounded, reference-based responses.
# """)

# st.markdown("---")

# # ----------------------------------------------------
# # About Project
# # ----------------------------------------------------

# st.subheader("📖 About This Project")

# st.write("""
# The **AI Health Symptom Information Assistant** is an AI-powered application that helps users explore possible health-related information based on the symptoms they describe.

# It uses **Retrieval Augmented Generation (RAG)** to retrieve information from verified medical reference documents, ensuring that responses are grounded in trusted sources rather than relying on generic AI-generated content.

# This application is intended to provide educational health information and should not be used as a substitute for professional medical advice, diagnosis, or treatment.
# """)

# st.markdown("---")

# # ----------------------------------------------------
# # Medical Disclaimer
# # ----------------------------------------------------

# st.subheader("⚠ Medical Disclaimer")

# st.warning("""
# This application is intended **only for informational purposes**.

# It **does not diagnose diseases**, prescribe treatments, or replace professional medical advice.

# Always consult a qualified healthcare professional for any medical concerns or emergencies.
# """)

# st.markdown("---")

# st.caption(
#     "© 2026 AI Health Symptom Information Assistant | Version 1.0"
# )

import streamlit as st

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
# Header
# ==========================================================

st.markdown("""
<div class="dashboard-header">
<h1>🏠 Project Overview</h1>
<p>
Learn about the AI Health Symptom Information Assistant,
its features, technologies and workflow.
</p>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# Overview
# ==========================================================

st.markdown("""
<div class="card">

<h2>🩺 AI Health Symptom Information Assistant</h2>

<p>

The AI Health Symptom Information Assistant is an educational
healthcare application that provides information about symptoms
using Retrieval Augmented Generation (RAG).

Instead of generating random AI answers, the assistant searches
verified medical documents and then generates responses grounded
in trusted information.

</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================================
# Technologies
# ==========================================================

st.subheader("⚙ Technologies Used")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
<div class="info-card">

### 🤖 Artificial Intelligence

- Google Gemini
- Prompt Engineering
- Responsible AI

</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="info-card">

### 📚 Retrieval

- FAISS Vector Database
- Sentence Transformers
- Semantic Search

</div>
""", unsafe_allow_html=True)

with col2:

    st.markdown("""
<div class="info-card">

### 💻 Frontend

- Streamlit
- Custom CSS
- Responsive Dashboard

</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="info-card">

### 📄 Document Processing

- PDF
- DOCX
- TXT

</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================================
# Workflow
# ==========================================================

st.subheader("🔄 System Workflow")

st.markdown("""
<div class="card">

1️⃣ Upload verified medical reference documents.

⬇

2️⃣ Documents are divided into smaller text chunks.

⬇

3️⃣ Sentence Transformer creates embeddings.

⬇

4️⃣ FAISS stores vector embeddings.

⬇

5️⃣ User enters symptoms.

⬇

6️⃣ Similar medical information is retrieved.

⬇

7️⃣ Google Gemini generates the final grounded response.

</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================================
# Features
# ==========================================================

st.subheader("✨ Key Features")

c1, c2 = st.columns(2)

with c1:

    st.success("""
✅ Symptom Checker

✅ Upload Medical Documents

✅ Chat History

✅ Educational Responses
""")

with c2:

    st.success("""
✅ Retrieval Augmented Generation

✅ Verified Medical References

✅ Responsible AI

✅ Safety Disclaimer
""")

st.write("")

# ==========================================================
# Responsible AI
# ==========================================================

st.markdown("""
<div class="success-card">

<h3>Responsible AI</h3>

<ul>

<li>Grounded Responses</li>

<li>Verified Medical Documents</li>

<li>No Medical Diagnosis</li>

<li>Hallucination Reduction</li>

<li>Always Recommend Doctor Consultation</li>

</ul>

</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================================
# Disclaimer
# ==========================================================

st.markdown("""
<div class="warning-card">

<h3>⚠ Medical Disclaimer</h3>

This application provides educational information only.

It is NOT intended to diagnose diseases,
recommend treatments,
or replace professional medical advice.

Always consult a qualified healthcare professional.

</div>
""", unsafe_allow_html=True)

st.write("")

# ==========================================================
# Footer
# ==========================================================

st.markdown("""
<div class="custom-footer">

© 2026 AI Health Symptom Information Assistant

</div>
""", unsafe_allow_html=True)