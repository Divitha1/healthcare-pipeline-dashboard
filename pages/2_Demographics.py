import streamlit as st
import pandas as pd
import plotly.express as px

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="Demographics", page_icon="👥", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    return df

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("👥 Patient Demographics")
st.markdown("---")

# ── Filters ────────────────────────────────────────────
st.sidebar.header("🔍 Filters")
gender = st.sidebar.multiselect(
    "Select Gender",
    options = df['Gender'].unique(),
    default = df['Gender'].unique()
)
age_group = st.sidebar.multiselect(
    "Select Age Group",
    options = df['Age_Group'].unique(),
    default = df['Age_Group'].unique()
)

df_filtered = df[
    (df['Gender'].isin(gender)) &
    (df['Age_Group'].isin(age_group))
]

# ── KPI Metrics ────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Total Patients", f"{len(df_filtered):,}")
col2.metric("Average Age",    f"{df_filtered['Age'].mean():.1f} years")
col3.metric("Gender Count",   f"{df_filtered['Gender'].nunique()}")

st.markdown("---")

# ── Row 1 ──────────────────────────────────────────────
col1, col2 = st.columns(2)

# Gender distribution
with col1:
    st.subheader("⚧ Gender Distribution")
    gender_counts = df_filtered['Gender'].value_counts().reset_index()
    gender_counts.columns = ['Gender', 'Count']
    fig1 = px.pie(
        gender_counts,
        names='Gender', values='Count',
        title="Patient Distribution by Gender",
        color_discrete_sequence=['#636EFA', '#EF553B'],
        hole=0.4
    )
    st.plotly_chart(fig1, use_container_width=True)

# Age group distribution
with col2:
    st.subheader("🎂 Age Group Distribution")
    age_counts = df_filtered['Age_Group'].value_counts().reset_index()
    age_counts.columns = ['Age Group', 'Count']
    fig2 = px.bar(
        age_counts,
        x='Age Group', y='Count',
        color='Age Group',
        title="Patient Count by Age Group"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2 ──────────────────────────────────────────────
col3, col4 = st.columns(2)

# Age histogram
with col3:
    st.subheader("📊 Age Distribution")
    fig3 = px.histogram(
        df_filtered,
        x='Age', nbins=20,
        color='Gender',
        title="Age Distribution by Gender",
        barmode='overlay'
    )
    st.plotly_chart(fig3, use_container_width=True)

# Blood group distribution
with col4:
    st.subheader("🩸 Blood Group Distribution")
    blood_counts = df_filtered['Blood_Type'].value_counts().reset_index()
    blood_counts.columns = ['Blood Type', 'Count']
    fig4 = px.bar(
        blood_counts,
        x='Blood Type', y='Count',
        color='Blood Type',
        title="Patient Count by Blood Group"
    )
    st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** | Zeptrax AI Internship Project")