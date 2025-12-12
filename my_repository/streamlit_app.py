import streamlit as st

# 🌈 Custom CSS for visual identity
st.markdown("""
    <style>
        body {
            background-color: #F9FAFB;
        }
        h1, h2, h3 {
            color: #2563EB;
        }
        .stButton button {
            background-color: #0891B2;
            color: white;
            border-radius: 5px;
        }
        .stButton button:hover {
            background-color: #2563EB;
        }
        .cta-button {
            background-color: #F97316 !important;
            color: white !important;
            border-radius: 5px !important;
            padding: 0.5em 1em;
            border: none;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# 🛡️ Initialize role in session_state
if "role" not in st.session_state:
    st.session_state.role = None

ROLES = [None, "Admin", "Analyst", "Doctor", "Pharmacy", "Reciption"]

# 🔐 Login page
def login():
    st.header("Log in")
    role = st.selectbox("Choose your role", ROLES, key="role_selectbox_login")
    if st.button("Log in", key="login_button"):
        st.session_state.role = role
        st.rerun()

# 🚪 Logout page
def logout():
    st.session_state.role = None
    st.rerun()

# 🎭 Current role
role = st.session_state.role

# ⚙️ Account pages
logout_page = st.Page(logout, title="Log out", icon=":material/logout:")
settings = st.Page("settings.py", title="Settings", icon=":material/settings:")

# 🧑‍💼 Admin pages
admin_pages = [
    st.Page("admin/dashboard.py", title="Dashboard", icon=":material/dashboard:", default=(role == "Admin")),
    st.Page("admin/hr.py", title="HR", icon=":material/group:"),
    st.Page("admin/reports.py", title="Admin Reports", icon=":material/assessment:")
]

# 📊 Analyst pages
analyst_pages = [
    st.Page("analyst/report.py", title="Analyst Reports", icon=":material/analytics:", default=(role == "Analyst"))
]

# 🩺 Doctor pages
doctor_pages = [
    st.Page("doctor/appointment.py", title="Appointments", icon=":material/event:", default=(role == "Doctor")),
    st.Page("doctor/my_patients.py", title="My Patients", icon=":material/group:")
]

# 💊 Pharmacy pages
pharmacy_pages = [
    st.Page("pharmacy/inventory.py", title="Inventory", icon=":material/inventory:", default=(role == "Pharmacy"))
]

# 🧾 Reception pages
reciption_pages = [
    st.Page("reciption/add_patient.py", title="Add Patient", icon=":material/person_add:", default=(role == "Reciption")),
    st.Page("reciption/appointments.py", title="Appointments", icon=":material/event:"),
    st.Page("reciption/billing.py", title="Billing", icon=":material/receipt:")
]

# 🖥️ App header
st.title("Patient Tracker System")
st.logo("images/horizontal_blue.png", icon_image="images/icon_blue.png")

# 🧭 Build navigation based on role
page_dict = {}

if role in ["Admin", "Analyst"]:
    page_dict["Analyst"] = analyst_pages
if role in ["Admin", "Doctor"]:
    page_dict["Doctor"] = doctor_pages
if role in ["Admin", "Pharmacy"]:
    page_dict["Pharmacy"] = pharmacy_pages
if role in ["Admin", "Reciption"]:
    page_dict["Reciption"] = reciption_pages
if role == "Admin":
    page_dict["Admin"] = admin_pages

# 📂 Show navigation or login page
if role:
    pg = st.navigation({"Account": [logout_page, settings]} | page_dict)
else:
    pg = st.navigation([st.Page(login)])

pg.run()

# 📣 CTA button
st.markdown('<button class="cta-button">Request Technical Support</button>', unsafe_allow_html=True)
