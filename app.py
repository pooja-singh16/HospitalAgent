import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Hospital Agent",
    page_icon="🏥",
    layout="wide"
)

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("❌ GROQ_API_KEY not found in .env file.")
    st.stop()

client = Groq(api_key=api_key)

# -----------------------------
# Load Doctors Data
# -----------------------------
try:
    doctors = pd.read_csv("doctors.csv")
except Exception:
    st.error("❌ doctors.csv not found.")
    st.stop()

# -----------------------------
# Title
# -----------------------------
st.title("🏥 AI Hospital Agent")
st.markdown("### Smart Healthcare Assistant using Groq AI")

st.divider()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Hospital Information")
st.sidebar.success("AI Powered Hospital Assistant")
st.sidebar.info(
    """
    Features

    ✅ AI Medical Guidance

    ✅ Doctor Recommendation

    ✅ Appointment Slot

    ✅ Patient Report
    """
)

# -----------------------------
# Patient Details
# -----------------------------
st.subheader("📝 Patient Details")

col1, col2 = st.columns(2)

with col1:
    patient_name = st.text_input("Patient Name")

with col2:
    age = st.number_input("Age", 1, 120)

gender = st.selectbox(
    "Gender",
    ["Male", "Female", "Other"]
)

symptoms = st.text_area(
    "Symptoms",
    placeholder="Example: Fever, cough, headache..."
)

# -----------------------------
# AI Button
# -----------------------------
if st.button("🔍 Analyze Symptoms"):

    if patient_name == "" or symptoms == "":
        st.warning("Please fill all required fields.")
        st.stop()

    prompt = f"""
You are an experienced hospital assistant.

Patient Name: {patient_name}
Age: {age}
Gender: {gender}
Symptoms: {symptoms}

Provide:

1. Most suitable hospital department
2. Short medical advice
3. Emergency level (Low/Medium/High)

Keep the answer professional.
"""

    with st.spinner("Analyzing patient..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        advice = response.choices[0].message.content

    # -----------------------------
    # Doctor Recommendation
    # -----------------------------
    doctor = doctors.iloc[0]

    st.success("✅ Analysis Completed")

    st.subheader("👨‍⚕️ Assigned Doctor")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Doctor", doctor["doctor_name"])

    with c2:
        st.metric("Ward", doctor["ward"])

    with c3:
        st.metric("Next Slot", doctor["next_slot"])

    st.divider()

    st.subheader("🤖 AI Recommendation")

    st.write(advice)

    st.divider()

    st.subheader("📄 Patient Report")

    st.write(f"**Patient:** {patient_name}")
    st.write(f"**Age:** {age}")
    st.write(f"**Gender:** {gender}")
    st.write(f"**Symptoms:** {symptoms}")
    st.write(f"**Doctor:** {doctor['doctor_name']}")
    st.write(f"**Ward:** {doctor['ward']}")
    st.write(f"**Appointment:** {doctor['next_slot']}")

st.divider()

st.caption("Developed by Pooja Singh | AI Hospital Agent")