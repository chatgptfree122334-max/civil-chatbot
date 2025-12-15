import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Civil Engineering Assistant", layout="centered")

st.title("🏗️ Civil Engineering Project Assistant")
st.write(
    "This assistant helps collect project details for **remote civil & structural engineering services**."
)

if "step" not in st.session_state:
    st.session_state.step = 0
if "data" not in st.session_state:
    st.session_state.data = {}

# STEP 0 – START
if st.session_state.step == 0:
    if st.button("▶ Start"):
        st.session_state.step = 1

# STEP 1 – USER TYPE
elif st.session_state.step == 1:
    st.subheader("Who are you?")
    user_type = st.radio(
        "Select one:",
        ["Homeowner / Individual Client", "Architect / Contractor", "Engineering Firm / Company"]
    )
    if st.button("Next"):
        st.session_state.data["User Type"] = user_type
        st.session_state.step = 2

# STEP 2 – CONDITIONAL QUESTIONS
elif st.session_state.step == 2:
    user_type = st.session_state.data["User Type"]

    if user_type == "Homeowner / Individual Client":
        st.subheader("Project Details")
        st.session_state.data["Building Type"] = st.selectbox(
            "Type of building", ["Residential", "Commercial"]
        )
        st.session_state.data["Floors"] = st.selectbox(
            "Number of floors", ["Single storey", "G+1 to G+3", "G+4 and above"]
        )
        st.session_state.data["Country"] = st.text_input("Project location (country)")
        st.session_state.data["Drawings"] = st.radio(
            "Do you have architectural drawings?", ["Yes", "No"]
        )

    elif user_type == "Architect / Contractor":
        st.subheader("Project Details")
        st.session_state.data["Support Needed"] = st.multiselect(
            "What support do you need?",
            ["Structural design", "Drafting & detailing", "BIM / Revit modeling"]
        )
        st.session_state.data["Project Size"] = st.text_input(
            "Approximate project size (area or floors)"
        )
        st.session_state.data["Software"] = st.multiselect(
            "Which software do you use?",
            ["AutoCAD", "Revit", "ETABS"]
        )

    else:
        st.subheader("Company Requirements")
        st.session_state.data["Collaboration Type"] = st.radio(
            "Type of collaboration",
            ["Project-based", "Long-term remote support"]
        )
        st.session_state.data["Services"] = st.multiselect(
            "Required services",
            ["ETABS modeling", "Revit Structure", "AutoCAD drawings", "Civil 3D / Water / Sewer"]
        )
        st.session_state.data["Typical Projects"] = st.text_area(
            "Briefly describe your typical projects"
        )

    if st.button("Next"):
        st.session_state.step = 3

# STEP 3 – BUDGET
elif st.session_state.step == 3:
    st.subheader("Budget & Timeline")
    st.session_state.data["Budget"] = st.selectbox(
        "Estimated budget range",
        ["Under $1,000", "$1,000 – $3,000", "$3,000+", "Not sure"]
    )
    if st.button("Next"):
        st.session_state.step = 4

# STEP 4 – CONTACT INFO
elif st.session_state.step == 4:
    st.subheader("Contact Information")
    st.session_state.data["Name"] = st.text_input("Your name")
    st.session_state.data["Email"] = st.text_input("Email address")
    st.session_state.data["Contact Method"] = st.text_input(
        "Preferred contact method (Email / WhatsApp / LinkedIn)"
    )

    if st.button("Submit"):
        st.session_state.data["Timestamp"] = datetime.now().isoformat()

        try:
            df = pd.read_csv("leads.csv")
            df = pd.concat([df, pd.DataFrame([st.session_state.data])], ignore_index=True)
        except FileNotFoundError:
            df = pd.DataFrame([st.session_state.data])

        df.to_csv("leads.csv", index=False)

        st.session_state.step = 5

# STEP 5 – THANK YOU
elif st.session_state.step == 5:
    st.success("Thank you! Your details have been submitted successfully.")
    st.write(
        "⚠️ This assistant provides preliminary information only. "
        "Final designs are prepared and verified by qualified civil engineers."
    )
