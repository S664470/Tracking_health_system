import streamlit as st
import pandas as pd

st.header("🧑‍⚕️ Patient Records")
st.write(f"Welcome, Dr. {st.session_state.role}")

# بيانات المرضى الوهمية
patients = pd.DataFrame({
    "Name": ["Ali", "Sara", "Mohamed", "Lina"],
    "Age": [34, 28, 45, 19],
    "Condition": ["Diabetes", "Flu", "Hypertension", "Asthma"],
    "Last Visit": ["2025-08-01", "2025-07-28", "2025-07-15", "2025-08-10"]
})

# عرض الجدول
st.dataframe(patients)

# بحث عن مريض
search_name = st.text_input("🔍 Search by name")
if search_name:
    result = patients[patients["Name"].str.contains(search_name, case=False)]
    st.subheader("Search Results")
    st.dataframe(result)
