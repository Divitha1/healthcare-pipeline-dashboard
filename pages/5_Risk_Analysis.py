import streamlit as st
import pandas as pd
import plotly.express as px

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="Risk Analysis", page_icon="⚠️", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    return df

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("⚠️ Risk Analysis")
st.markdown("---")

# ── Filters ────────────────────────────────────────────
st.sidebar.header("🔍 Filters")
risk_cat = st.sidebar.multiselect(
    "Select Risk Category",
    options = df['Risk_Category'].unique(),
    default = df['Risk_Category'].unique()
)
condition = st.sidebar.multiselect(
    "Select Medical Condition",
    options = df['Medical_Condition'].unique(),
    default = df['Medical_Condition'].unique()
)
age_group = st.sidebar.multiselect(
    "Select Age Group",
    options = df['Age_Group'].unique(),
    default = df['Age_Group'].unique()
)

df_filtered = df[
    (df['Risk_Category'].isin(risk_cat)) &
    (df['Medical_Condition'].isin(condition)) &
    (df['Age_Group'].isin(age_group))
]

# ── KPI Metrics ────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Patients",
            f"{len(df_filtered):,}")
col2.metric("High Risk Patients",
            f"{(df_filtered['Risk_Category'] == 'High Risk').sum():,}")
col3.metric("Medium Risk Patients",
            f"{(df_filtered['Risk_Category'] == 'Medium Risk').sum():,}")
col4.metric("Readmission Risk",
            f"{df_filtered['Readmission_Risk'].sum():,}")

st.markdown("---")

# ── Row 1 ──────────────────────────────────────────────
col1, col2 = st.columns(2)

# Risk category distribution
with col1:
    st.subheader("📊 Risk Category Distribution")
    risk_counts = df_filtered['Risk_Category'].value_counts().reset_index()
    risk_counts.columns = ['Risk Category', 'Count']
    fig1 = px.pie(
        risk_counts,
        names='Risk Category', values='Count',
        title="Patient Risk Distribution",
        color='Risk Category',
        color_discrete_map={
            'High Risk'  : '#FF4B4B',
            'Medium Risk': '#FFA500',
            'Low Risk'   : '#00CC96'
        },
        hole=0.4
    )
    st.plotly_chart(fig1, use_container_width=True)

# High risk by condition
with col2:
    st.subheader("🦠 High Risk by Condition")
    high_risk = df_filtered[
        df_filtered['Risk_Category'] == 'High Risk'
    ]['Medical_Condition'].value_counts().reset_index()
    high_risk.columns = ['Condition', 'Count']
    fig2 = px.bar(
        high_risk,
        x='Condition', y='Count',
        color='Condition',
        title="High Risk Patients by Medical Condition"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2 ──────────────────────────────────────────────
col3, col4 = st.columns(2)

# Risk by age group
with col3:
    st.subheader("🎂 Risk by Age Group")
    risk_age = df_filtered.groupby(
        ['Age_Group', 'Risk_Category']
    ).size().reset_index(name='Count')
    fig3 = px.bar(
        risk_age,
        x='Age_Group', y='Count',
        color='Risk_Category',
        title="Risk Category by Age Group",
        barmode='group',
        color_discrete_map={
            'High Risk'  : '#FF4B4B',
            'Medium Risk': '#FFA500',
            'Low Risk'   : '#00CC96'
        }
    )
    st.plotly_chart(fig3, use_container_width=True)

# Readmission risk
with col4:
    st.subheader("🔄 Readmission Risk")
    readmission = df_filtered['Readmission_Risk'].value_counts().reset_index()
    readmission.columns = ['Readmission', 'Count']
    readmission['Readmission'] = readmission['Readmission'].map(
        {0: 'Not at Risk', 1: 'At Risk'}
    )
    fig4 = px.pie(
        readmission,
        names='Readmission', values='Count',
        title="Patient Readmission Risk",
        color='Readmission',
        color_discrete_map={
            'At Risk'    : '#FF4B4B',
            'Not at Risk': '#00CC96'
        },
        hole=0.4
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Risk score distribution ────────────────────────────
st.markdown("---")
st.subheader("📈 Risk Score Distribution")
fig5 = px.histogram(
    df_filtered,
    x='Risk_Score',
    color='Risk_Category',
    title="Distribution of Risk Scores",
    color_discrete_map={
        'High Risk'  : '#FF4B4B',
        'Medium Risk': '#FFA500',
        'Low Risk'   : '#00CC96'
    }
)
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** | Zeptrax AI Internship Project")