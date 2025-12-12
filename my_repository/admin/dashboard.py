import streamlit as st

st.header("📊 Admin Dashboard")

st.write(f"Welcome, {st.session_state.role}!")

# ملخص سريع
col1, col2, col3 = st.columns(3)
col1.metric("Total Patients", "128")
col2.metric("Appointments Today", "23")
col3.metric("Pending Bills", "$1,250")

# رسم بياني بسيط
st.subheader("Patient Age Distribution")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

ages = np.random.randint(1, 90, size=128)
fig, ax = plt.subplots()
ax.hist(ages, bins=10, color="skyblue")
st.pyplot(fig)
