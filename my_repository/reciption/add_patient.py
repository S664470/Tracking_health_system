import streamlit as st
import pandas as pd

st.header("📝 Patient Registration")

# زر فتح/إغلاق الشريط الجانبي
show_sidebar = st.toggle("📂 Show Sidebar", value=True)
if show_sidebar:
    with st.sidebar:
        st.header("🔍 Search Mode")
        search_query = st.text_input("Search Patient Name")
        search_date = st.date_input("Search by Date")
        if st.button("Search"):
            st.success(f"Searching for {search_query} on {search_date}")

# باقي الصفحة الرئيسية
st.title("🧾 Medical Record")
st.write("Use the sidebar to search for patient records.")


# نموذج تسجيل مريض جديد
with st.form("register_patient"):
    name = st.text_input("Patient Name")
    age = st.number_input("Age", min_value=0)
    gender = st.selectbox("Gender", ["Male", "Female"])
    phone = st.text_input("Phone Number")
    condition = st.text_input("Initial Complaint")
    submitted = st.form_submit_button("Register")
    if submitted:
        st.success(f"Patient {name} registered successfully.")

# عرض المرضى المسجلين (بيانات وهمية)
st.subheader("📋 Registered Patients")
patients = pd.DataFrame({
    "Name": ["Ali", "Sara", "Mohamed"],
    "Age": [34, 28, 45],
    "Gender": ["Male", "Female", "Male"],
    "Phone": ["01012345678", "01198765432", "01234567890"],
    "Condition": ["Flu", "Diabetes", "Hypertension"]
})
st.dataframe(patients)
import streamlit as st



