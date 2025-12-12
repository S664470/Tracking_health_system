import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.header("📅 Appointment Management")

# نموذج حجز موعد
with st.form("book_appointment"):
    patient_name = st.text_input("Patient Name")
    doctor = st.selectbox("Doctor", ["Dr. A", "Dr. B", "Dr. C"])
    date = st.date_input("Date", value=datetime.today())
    time = st.time_input("Time")
    status = st.selectbox("Status", ["Confirmed", "Pending"])
    submitted = st.form_submit_button("Book Appointment")
    if submitted:
        st.success(f"Appointment for {patient_name} booked with {doctor}.")

# جدول المواعيد (بيانات وهمية)
appointments = pd.DataFrame({
    "Patient": ["Ali", "Sara"],
    "Doctor": ["Dr. A", "Dr. B"],
    "Date": [datetime.today().date(), datetime.today().date() + timedelta(days=1)],
    "Time": ["10:00 AM", "11:30 AM"],
    "Status": ["Confirmed", "Pending"]
})
st.subheader("📋 Upcoming Appointments")
st.dataframe(appointments)
