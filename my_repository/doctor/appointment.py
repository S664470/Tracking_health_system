import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.header("🗓️ Doctor Appointments")
st.write(f"Welcome, Dr. {st.session_state.role}")

# جدول المواعيد الوهمي
appointments = pd.DataFrame({
    "Patient": ["Ali", "Sara", "Mohamed", "Lina"],
    "Date": [datetime.today() + timedelta(days=i) for i in range(4)],
    "Time": ["10:00 AM", "11:30 AM", "1:00 PM", "2:15 PM"],
    "Status": ["Confirmed", "Pending", "Confirmed", "Cancelled"]
})

st.subheader("Today's Appointments")
today = datetime.today().date()
today_appointments = appointments[appointments["Date"].dt.date == today]

st.dataframe(today_appointments)

# فلترة حسب الحالة
status_filter = st.selectbox("Filter by status", ["All", "Confirmed", "Pending", "Cancelled"])
if status_filter != "All":
    filtered = appointments[appointments["Status"] == status_filter]
    st.subheader(f"{status_filter} Appointments")
    st.dataframe(filtered)
