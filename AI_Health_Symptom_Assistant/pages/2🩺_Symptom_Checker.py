import streamlit as st
import time
from datetime import datetime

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
# Initialize Chat History
# ==========================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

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

# ==========================================================
# Page Title
# ==========================================================

st.title("🩺 AI Health Symptom Checker")

st.markdown("""
Describe your symptoms below to receive **evidence-based health information**
from the uploaded medical reference documents.

**This assistant provides educational information only and does NOT diagnose diseases.**
""")

st.divider()

# ==========================================================
# Symptom Input
# ==========================================================

st.subheader("📝 Enter Your Symptoms")

symptoms = st.text_area(
    "",
    height=170,
    placeholder="""
Example:

• Fever for 2 days
• Headache
• Sore throat
• Dry cough
"""
)

col1, col2 = st.columns([3,1])

with col1:
    analyze = st.button("🔍 Analyze Symptoms")

with col2:
    clear = st.button("🗑 Clear")

if clear:
    st.rerun()

st.divider()

# ==========================================================
# Default Screen
# ==========================================================

if not analyze:

    st.info("""
👈 Enter your symptoms above and click **Analyze Symptoms**.

The AI will search the uploaded medical reference documents
and provide evidence-based health information.
""")

# ==========================================================
# Validation
# ==========================================================

elif symptoms.strip() == "":

    st.warning("⚠ Please enter your symptoms.")

# ==========================================================
# Analysis
# ==========================================================

else:

    with st.spinner("Analyzing symptoms..."):
        time.sleep(2)

    st.success("✅ Analysis completed successfully.")

    st.divider()

    # ------------------------------------------------------
    # AI Response (Example)
    # ------------------------------------------------------

    ai_response = """
Based on the uploaded medical reference documents:

• Fever and headache commonly occur together in viral illnesses.

• Sore throat may indicate an upper respiratory tract infection.

• Adequate hydration and rest are generally recommended.

• Monitor symptoms if they continue for several days.
"""

    st.subheader("📌 Possible Health Information")

    st.info(ai_response)

    st.divider()

    # ------------------------------------------------------
    # Save Analysis to Chat History
    # ------------------------------------------------------

    st.session_state.chat_history.append({

        "timestamp": datetime.now().strftime("%d-%m-%Y %I:%M %p"),

        "question": symptoms,

        "answer": ai_response

    })

    # ------------------------------------------------------
    # Retrieved References
    # ------------------------------------------------------

    st.subheader("📚 Retrieved Medical References")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("✅ WHO Guidelines")

    with col2:
        st.success("✅ CDC Symptom Reference")

    with col3:
        st.success("✅ Mayo Clinic")

    st.divider()

    # ------------------------------------------------------
    # General Recommendations
    # ------------------------------------------------------

    st.subheader("💡 General Recommendations")

    st.success("""
✔ Drink plenty of water

✔ Get adequate rest

✔ Monitor body temperature

✔ Eat nutritious food

✔ Consult a healthcare professional if symptoms persist
""")

    st.divider()

    # ------------------------------------------------------
    # Symptom Severity
    # ------------------------------------------------------

    st.subheader("📊 Symptom Severity")

    severity = 40

    st.progress(severity)

    if severity <= 30:
        st.caption("Estimated Severity: Mild (Example Only)")
    elif severity <= 70:
        st.caption("Estimated Severity: Mild to Moderate (Example Only)")
    else:
        st.caption("Estimated Severity: Severe (Example Only)")

    st.divider()

    # ------------------------------------------------------
    # Emergency Warning
    # ------------------------------------------------------

    st.subheader("🚨 Seek Immediate Medical Care If You Experience")

    st.error("""
• Chest pain

• Difficulty breathing

• Loss of consciousness

• Severe bleeding

• Stroke symptoms

• High fever with confusion

• Persistent vomiting

• Seizures

• Sudden weakness on one side of the body
""")

    st.divider()

    # ------------------------------------------------------
    # Medical Disclaimer
    # ------------------------------------------------------

    st.warning("""
### ⚠ Medical Disclaimer

This assistant provides educational information only.

• It is **NOT** a medical diagnosis.

• Responses are generated using uploaded medical reference documents.

• Always consult a qualified healthcare professional.

• In an emergency, contact your nearest hospital immediately.
""")

# ==========================================================
# Footer
# ==========================================================

st.markdown("---")

st.caption(
    "© 2026 AI Health Symptom Information Assistant | Version 1.0"
)