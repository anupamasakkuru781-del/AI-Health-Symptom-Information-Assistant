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
# Page Header
# ==========================================================

st.title("💬 Chat History")

st.markdown("""
View all your previous symptom analyses.

Every time you analyze symptoms in the **Symptom Checker** page,
the conversation will automatically be stored here.
""")

st.divider()

# ==========================================================
# No History
# ==========================================================

if len(st.session_state.chat_history) == 0:

    st.info("""
### 📭 No Chat History Available

You haven't analyzed any symptoms yet.

Go to **🩺 Symptom Checker** and click **Analyze Symptoms**.

Your analysis will automatically appear here.
""")

# ==========================================================
# Display History
# ==========================================================

else:

    st.success(
        f"Total Analyses Available : {len(st.session_state.chat_history)}"
    )

    st.divider()

    # Latest chat appears first
    history = list(reversed(st.session_state.chat_history))

    for i, chat in enumerate(history, start=1):

        with st.expander(
            f"🩺 Analysis {i} | {chat['timestamp']}",
            expanded=(i == 1)
        ):

            st.markdown("### 👤 Symptoms")

            st.write(chat["question"])

            st.markdown("---")

            st.markdown("### 🤖 AI Health Information")

            st.info(chat["answer"])

            st.markdown("---")

            st.success("📚 Sources Used")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.success("WHO")

            with col2:
                st.success("CDC")

            with col3:
                st.success("Mayo Clinic")

# ==========================================================
# Statistics
# ==========================================================

st.divider()

st.subheader("📊 Chat Statistics")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Total Analyses",
        len(st.session_state.chat_history)
    )

with col2:

    if len(st.session_state.chat_history) > 0:
        st.metric(
            "Latest Status",
            "Saved"
        )
    else:
        st.metric(
            "Latest Status",
            "None"
        )

with col3:

    st.metric(
        "History",
        "Available"
    )

# ==========================================================
# Clear History
# ==========================================================

st.divider()

if len(st.session_state.chat_history) > 0:

    if st.button("🗑 Clear Chat History"):

        st.session_state.chat_history.clear()

        st.success("Chat history cleared successfully.")

        st.rerun()

# ==========================================================
# Information
# ==========================================================

st.divider()

st.info("""
### ℹ About Chat History

This page automatically stores every symptom analysis performed using the Symptom Checker.

Each saved analysis contains:

• Date & Time

• Symptoms entered

• AI-generated health information

This history is available during the current Streamlit session.
""")

# ==========================================================
# Medical Disclaimer
# ==========================================================

st.warning("""
### ⚠ Medical Disclaimer

This assistant provides educational information only.

It does **NOT** diagnose diseases or prescribe treatments.

Always consult a qualified healthcare professional for medical advice.

In case of an emergency, contact your nearest hospital immediately.
""")

# ==========================================================
# Footer
# ==========================================================

st.markdown("---")

st.caption(
    "© 2026 AI Health Symptom Information Assistant | Version 1.0"
)