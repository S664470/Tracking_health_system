import streamlit as st

st.header("📈 Reports & Analytics")

st.write(f"Logged in as: {st.session_state.role}")

# تقارير مالية
st.subheader("Monthly Financial Summary")
st.bar_chart({
    "January": 12000,
    "February": 15000,
    "March": 17000,
    "April": 14000
})

# تقارير المرضى
st.subheader("Patient Visits by Department")
st.line_chart({
    "General": [30, 45, 50, 60],
    "Dental": [10, 20, 25, 30],
    "Pediatrics": [15, 18, 22, 28]
})
