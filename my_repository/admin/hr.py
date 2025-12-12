import streamlit as st
import pandas as pd

st.header("👥 HR Management")

st.write(f"Logged in as: {st.session_state.role}")

# نموذج إضافة موظف
with st.form("add_staff"):
    name = st.text_input("Staff Name")
    role = st.selectbox("Role", ["Doctor", "Receptionist", "Pharmacist", "Analyst"])
    salary = st.number_input("Monthly Salary", min_value=0)
    submitted = st.form_submit_button("Add Staff")
    if submitted:
        st.success(f"Staff member {name} added successfully.")

# جدول الموظفين (مثال وهمي)
st.subheader("Current Staff")
staff_data = pd.DataFrame({
    "Name": ["Dr. A", "Nurse B", "Receptionist C"],
    "Role": ["Doctor", "Pharmacist", "Receptionist"],
    "Salary": [3000, 2200, 1800]
})
st.dataframe(staff_data)
