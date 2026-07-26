# import streamlit as st

# from utils.logger import log_application_start

# log_application_start()

# # ----------------------------------------------------
# # Page Configuration
# # ----------------------------------------------------

# st.set_page_config(
#     page_title="AI Health Symptom Information Assistant",
#     page_icon="🩺",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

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
# # Sidebar
# # ----------------------------------------------------

# with st.sidebar:

#     st.image("assets/logo.png", width=220)

#     st.markdown(
#         """
#         <h3 style="
#         text-align:center;
#         color:#0056b3;
#         margin-top:5px;
#         margin-bottom:0;">
#         AI Health Symptom<br>
#         Information Assistant
#         </h3>
#         """,
#         unsafe_allow_html=True
#     )

#     st.markdown(
#         """
#         <div style="
#         text-align:center;
#         color:gray;
#         font-size:14px;">
#         Version 1.0
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

#     st.markdown("---")

# # ----------------------------------------------------
# # Main Page
# # ----------------------------------------------------

# # ---------- Banner ----------

# st.image(
#     "assets/banner.png",
#     use_container_width=True
# )

# st.markdown("<br>", unsafe_allow_html=True)

# # ----------------------------------------------------
# # Welcome Section
# # ----------------------------------------------------

# st.write("""
# Welcome to your **AI-powered Health Symptom Information Assistant**.

# This application provides **general educational information** about health symptoms using **verified medical reference documents**.

# Instead of generating random responses, the assistant retrieves relevant information from trusted medical resources using **Retrieval Augmented Generation (RAG)**.

# Use the navigation menu on the left to explore the application.
# """)

# st.markdown("<br>", unsafe_allow_html=True)

# # ----------------------------------------------------
# # Project Features
# # ----------------------------------------------------

# st.info("""
# ### 📌 Project Features

# - 🩺 Symptom Checker

# - 📄 Upload Medical Reference Documents

# - 💬 Chat History

# - 🤖 AI-powered Health Information (RAG)

# - ⚠ Medical Disclaimer & Safety Guidance
# """)

# st.markdown("---")

# st.caption(
#     "© 2026 AI Health Symptom Information Assistant | Version 1.0"
# )

import streamlit as st

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="AI Health Symptom Information Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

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

# ==========================================================
# Sidebar
# ==========================================================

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

    st.success("""
🏠 Home

🩺 Symptom Checker

📄 Upload Documents

💬 Chat History
""")

    st.markdown("---")

    st.warning("""
⚠ **Medical Disclaimer**

This assistant provides educational
health information only.

It does NOT diagnose diseases.

Always consult a qualified
healthcare professional.
""")

    st.markdown("---")

    st.caption("Developed using Streamlit + RAG + Gemini")

# ==========================================================
# Dashboard Header
# ==========================================================

st.markdown("""
<div class="dashboard-header">
<h1>🩺 AI Health Symptom Information Assistant</h1>
<p>
AI-powered educational health information using
Retrieval Augmented Generation (RAG)
and verified medical reference documents.
</p>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# Banner
# ==========================================================

st.image(
    "assets/banner.png",
    use_container_width=True
)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Dashboard Statistics
# ==========================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Medical Documents",
        "0"
    )

with col2:
    st.metric(
        "Symptoms Analyzed",
        "0"
    )

with col3:
    st.metric(
        "AI Responses",
        "0"
    )

with col4:
    st.metric(
        "System Status",
        "Ready"
    )

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Welcome Card
# ==========================================================

st.markdown("""
<div class="card">

<h2>👋 Welcome</h2>

<p>

Welcome to the <b>AI Health Symptom Information Assistant</b>.

This application provides educational health information
using verified medical reference documents.

Instead of generating random AI answers,
the system retrieves relevant information
from trusted medical resources using
<b>Retrieval Augmented Generation (RAG)</b>.

The assistant always recommends consulting
a healthcare professional rather than
providing medical diagnoses.

</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Project Features
# ==========================================================

st.subheader("✨ Project Features")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
<div class="info-card">

<h3>🩺 Symptom Checker</h3>

Describe your symptoms and receive
AI-generated educational information
grounded in verified medical documents.

</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="info-card">

<h3>📄 Upload Medical Documents</h3>

Upload trusted PDF documents that will
serve as the knowledge base for the RAG system.

</div>
""", unsafe_allow_html=True)

with col2:

    st.markdown("""
<div class="info-card">

<h3>💬 Chat History</h3>

Review previous conversations
and symptom analyses.

</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="info-card">

<h3>🤖 RAG Powered</h3>

Answers are generated only from
retrieved medical documents,
reducing hallucinations.

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# About Project
# ==========================================================

st.markdown("""
<div class="card">

<h2>📖 About the Project</h2>

<p>

The AI Health Symptom Information Assistant
uses modern Generative AI techniques
combined with Retrieval Augmented Generation (RAG)
to provide educational health information.

The system retrieves information from
verified medical reference documents before
generating responses using Google Gemini.

This ensures that responses remain grounded
in trusted medical knowledge.

</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Responsible AI
# ==========================================================

st.markdown("""
<div class="success-card">

<h3>✅ Responsible AI Principles</h3>

<ul>

<li>Retrieval Augmented Generation (RAG)</li>

<li>Grounded medical responses</li>

<li>Hallucination mitigation</li>

<li>Safety disclaimer</li>

<li>Educational information only</li>

</ul>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Medical Disclaimer
# ==========================================================

st.markdown("""
<div class="warning-card">

<h3>⚠ Medical Disclaimer</h3>

<p>

This application is intended for educational
purposes only.

It does NOT diagnose diseases,
recommend treatments,
or replace qualified healthcare professionals.

Always consult a licensed doctor
for medical advice.

</p>

</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================================
# Footer
# ==========================================================

st.markdown("""
<div class="custom-footer">

© 2026 AI Health Symptom Information Assistant

<br>

Built with ❤️ using Streamlit • FAISS •
Sentence Transformers • Google Gemini

</div>
""", unsafe_allow_html=True)

from chatbot.gemini import ask_gemini

print("=" * 40)
print("       AI CHATBOT")
print("=" * 40)

while True:

    question = input("You : ")

    if question.lower() == "exit":
        print("AI : Goodbye!")
        break

    answer = ask_gemini(question)

    print("\nAI :", answer)
    print()