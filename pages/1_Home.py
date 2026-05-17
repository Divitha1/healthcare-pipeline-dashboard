import streamlit as st
import pandas as pd
import plotly.express as px

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="Home", page_icon="🏠", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    df['Date_of_Admission'] = pd.to_datetime(df['Date_of_Admission'])
    df['Discharge_Date']    = pd.to_datetime(df['Discharge_Date'])
    return df

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("🏠 Home — Overview")
st.markdown(f"Welcome, **{st.session_state.username}** 👋")
st.markdown("---")

# ── KPI Metrics ────────────────────────────────────────
st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Patients",     f"{len(df):,}")
col2.metric("Avg Billing Amount", f"₹{df['Billing_Amount'].mean():,.0f}")
col3.metric("Avg Length of Stay", f"{df['Length_of_Stay'].mean():.1f} days")
col4.metric("High Risk Patients", f"{(df['Risk_Category'] == 'High Risk').sum():,}")

st.markdown("---")

col1, col2 = st.columns(2)

# ── Top conditions ─────────────────────────────────────
with col1:
    st.subheader("🦠 Top Medical Conditions")
    top_conditions = df['Medical_Condition'].value_counts().reset_index()
    top_conditions.columns = ['Condition', 'Count']
    fig = px.bar(top_conditions, x='Condition', y='Count',
                 color='Condition', title="Patient Count by Condition")
    st.plotly_chart(fig, use_container_width=True)

# ── Admission type ─────────────────────────────────────
with col2:
    st.subheader("🏥 Admission Types")
    admission = df['Admission_Type'].value_counts().reset_index()
    admission.columns = ['Type', 'Count']
    fig2 = px.pie(admission, names='Type', values='Count',
                  title="Admission Type Distribution", hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** |")