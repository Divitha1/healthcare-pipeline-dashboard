import streamlit as st

# ── Page config ────────────────────────────────────────
st.set_page_config(
    page_title = "Healthcare Analytics System",
    page_icon  = "🏥",
    layout     = "centered"
)

# ── Login credentials ──────────────────────────────────
USERS = {
    "admin":   "healthcare123",
    "doctor":  "doctor123",
    "manager": "manager123"
}

# ── Session state ──────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# ── Login function ─────────────────────────────────────
def login(username, password):
    if username in USERS and USERS[username] == password:
        st.session_state.logged_in = True
        st.session_state.username  = username
        return True
    return False

# ── If already logged in ───────────────────────────────
if st.session_state.logged_in:
    st.success(f"✅ Welcome back, **{st.session_state.username}**!")
    st.info("👈 Use the sidebar to navigate to different pages")
    
    st.markdown("---")
    st.subheader("📋 Quick Overview")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Pages", "6")
    col2.metric("Total Charts", "7+")
    col3.metric("ML Model", "Active ✓")
    
    st.markdown("---")
    st.markdown("""
    ### 🏥 Healthcare Analytics System
    **Navigate using the sidebar to explore:**
    - 🏠 **Home** — Key metrics overview
    - 👥 **Demographics** — Patient age & gender analysis  
    - 🦠 **Diagnosis** — Medical condition insights
    - 💰 **Billing** — Cost & financial analysis
    - ⚠️ **Risk Analysis** — High risk patient identification
    - 📈 **Trends** — Admission trends over time
    - 🤖 **ML Model** — Readmission prediction
    """)
    
    st.markdown("---")
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.username  = ""
        st.rerun()

# ── Login page ─────────────────────────────────────────
else:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("# 🏥 Healthcare Analytics System")
    st.markdown("### Zeptrax AI Internship Project")
    st.markdown("---")
    
    st.markdown("### 🔐 Please Login to Continue")
    st.markdown("<br>", unsafe_allow_html=True)

    with st.form("login_form"):
        username = st.text_input("👤 Username", placeholder="Enter your username")
        password = st.text_input("🔑 Password", type="password", 
                                  placeholder="Enter your password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        submit = st.form_submit_button("🔓 Login", use_container_width=True)
        
        if submit:
            if username == "" or password == "":
                st.error("❌ Please enter both username and password!")
            elif login(username, password):
                st.success(f"✅ Welcome, {username}!")
                st.rerun()
            else:
                st.error("❌ Invalid username or password. Try again!")
    
    st.markdown("---")
    st.markdown("**Demo Credentials:**")
    st.code("""
Username: admin    | Password: healthcare123
Username: doctor   | Password: doctor123
Username: manager  | Password: manager123
    """)