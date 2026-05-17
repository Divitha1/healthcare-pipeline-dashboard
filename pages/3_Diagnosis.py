import streamlit as st
import pandas as pd
import plotly.express as px

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="Diagnosis", page_icon="🦠", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    return df

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("🦠 Diagnosis Analysis")
st.markdown("---")

# ── Filters ────────────────────────────────────────────
st.sidebar.header("🔍 Filters")
condition = st.sidebar.multiselect(
    "Select Medical Condition",
    options = df['Medical_Condition'].unique(),
    default = df['Medical_Condition'].unique()
)
admission_type = st.sidebar.multiselect(
    "Select Admission Type",
    options = df['Admission_Type'].unique(),
    default = df['Admission_Type'].unique()
)

df_filtered = df[
    (df['Medical_Condition'].isin(condition)) &
    (df['Admission_Type'].isin(admission_type))
]

# ── KPI Metrics ────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Total Patients",      f"{len(df_filtered):,}")
col2.metric("Unique Conditions",   f"{df_filtered['Medical_Condition'].nunique()}")
col3.metric("Avg Length of Stay",  f"{df_filtered['Length_of_Stay'].mean():.1f} days")

st.markdown("---")

# ── Row 1 ──────────────────────────────────────────────
col1, col2 = st.columns(2)

# Condition distribution
with col1:
    st.subheader("📊 Condition Distribution")
    condition_counts = df_filtered['Medical_Condition'].value_counts().reset_index()
    condition_counts.columns = ['Condition', 'Count']
    fig1 = px.bar(
        condition_counts,
        x='Condition', y='Count',
        color='Condition',
        title="Patient Count by Medical Condition"
    )
    st.plotly_chart(fig1, use_container_width=True)

# Condition by gender
with col2:
    st.subheader("⚧ Condition by Gender")
    cond_gender = df_filtered.groupby(
        ['Medical_Condition', 'Gender']
    ).size().reset_index(name='Count')
    fig2 = px.bar(
        cond_gender,
        x='Medical_Condition', y='Count',
        color='Gender',
        title="Medical Condition by Gender",
        barmode='group'
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2 ──────────────────────────────────────────────
col3, col4 = st.columns(2)

# Condition by age group
with col3:
    st.subheader("🎂 Condition by Age Group")
    cond_age = df_filtered.groupby(
        ['Medical_Condition', 'Age_Group']
    ).size().reset_index(name='Count')
    fig3 = px.bar(
        cond_age,
        x='Medical_Condition', y='Count',
        color='Age_Group',
        title="Medical Condition by Age Group",
        barmode='group'
    )
    st.plotly_chart(fig3, use_container_width=True)

# Avg stay by condition
with col4:
    st.subheader("⏱️ Avg Stay by Condition")
    stay_avg = df_filtered.groupby(
        'Medical_Condition'
    )['Length_of_Stay'].mean().reset_index()
    stay_avg.columns = ['Condition', 'Avg Stay (Days)']
    fig4 = px.bar(
        stay_avg,
        x='Condition', y='Avg Stay (Days)',
        color='Condition',
        title="Average Length of Stay by Condition"
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Medication analysis ────────────────────────────────
st.markdown("---")
st.subheader("💊 Medication Distribution")
med_counts = df_filtered['Medication'].value_counts().reset_index()
med_counts.columns = ['Medication', 'Count']
fig5 = px.pie(
    med_counts,
    names='Medication', values='Count',
    title="Most Prescribed Medications",
    hole=0.4
)
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** | Zeptrax AI Internship Project")