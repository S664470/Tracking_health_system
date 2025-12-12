import streamlit as st
import pandas as pd
from datetime import datetime

st.header("💳 Billing Management")
st.write(f"Logged in as: {st.session_state.role}")

# نموذج تسجيل فاتورة جديدة
st.subheader("➕ Add New Bill")
with st.form("add_bill"):
    patient_name = st.text_input("Patient Name")
    service = st.selectbox("Service", ["Consultation", "Lab Test", "Medication", "Follow-up"])
    amount = st.number_input("Amount (EGP)", min_value=0.0, step=0.5)
    date = st.date_input("Date", value=datetime.today())
    status = st.selectbox("Status", ["Paid", "Unpaid"])
    submitted = st.form_submit_button("Add Bill")
    if submitted:
        st.success(f"Bill for {patient_name} added successfully.")

# بيانات الفواتير الوهمية
st.subheader("📋 Billing Records")
bills = pd.DataFrame({
    "Patient": ["Ali", "Sara", "Mohamed"],
    "Service": ["Consultation", "Medication", "Lab Test"],
    "Amount": [150.0, 75.5, 200.0],
    "Date": ["2025-08-10", "2025-08-09", "2025-08-08"],
    "Status": ["Paid", "Unpaid", "Paid"]
})
st.dataframe(bills)

# فلترة حسب الحالة
status_filter = st.selectbox("🔍 Filter by status", ["All", "Paid", "Unpaid"])
if status_filter != "All":
    filtered_bills = bills[bills["Status"] == status_filter]
    st.subheader(f"{status_filter} Bills")
    st.dataframe(filtered_bills)
