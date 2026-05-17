import streamlit as st
import pandas as pd
import plotly.express as px

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="Billing", page_icon="💰", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    return df

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("💰 Billing & Cost Analysis")
st.markdown("---")

# ── Filters ────────────────────────────────────────────
st.sidebar.header("🔍 Filters")
condition = st.sidebar.multiselect(
    "Select Medical Condition",
    options = df['Medical_Condition'].unique(),
    default = df['Medical_Condition'].unique()
)
billing_cat = st.sidebar.multiselect(
    "Select Billing Category",
    options = df['Billing_Category'].unique(),
    default = df['Billing_Category'].unique()
)
insurance = st.sidebar.multiselect(
    "Select Insurance Provider",
    options = df['Insurance_Provider'].unique(),
    default = df['Insurance_Provider'].unique()
)

df_filtered = df[
    (df['Medical_Condition'].isin(condition)) &
    (df['Billing_Category'].isin(billing_cat)) &
    (df['Insurance_Provider'].isin(insurance))
]

# ── KPI Metrics ────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Patients",   f"{len(df_filtered):,}")
col2.metric("Total Revenue",    f"₹{df_filtered['Billing_Amount'].sum():,.0f}")
col3.metric("Avg Billing",      f"₹{df_filtered['Billing_Amount'].mean():,.0f}")
col4.metric("Max Billing",      f"₹{df_filtered['Billing_Amount'].max():,.0f}")

st.markdown("---")

# ── Row 1 ──────────────────────────────────────────────
col1, col2 = st.columns(2)

# Avg billing by condition
with col1:
    st.subheader("🦠 Avg Billing by Condition")
    billing_cond = df_filtered.groupby(
        'Medical_Condition'
    )['Billing_Amount'].mean().reset_index()
    billing_cond.columns = ['Condition', 'Avg Billing']
    fig1 = px.bar(
        billing_cond,
        x='Condition', y='Avg Billing',
        color='Condition',
        title="Average Billing Amount by Condition"
    )
    st.plotly_chart(fig1, use_container_width=True)

# Billing category distribution
with col2:
    st.subheader("📊 Billing Category")
    billing_cat_counts = df_filtered['Billing_Category'].value_counts().reset_index()
    billing_cat_counts.columns = ['Category', 'Count']
    fig2 = px.pie(
        billing_cat_counts,
        names='Category', values='Count',
        title="Billing Category Distribution",
        color='Category',
        color_discrete_map={
            'High'  : '#FF4B4B',
            'Medium': '#FFA500',
            'Low'   : '#00CC96'
        },
        hole=0.4
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2 ──────────────────────────────────────────────
col3, col4 = st.columns(2)

# Billing by insurance provider
with col3:
    st.subheader("🏦 Billing by Insurance Provider")
    billing_ins = df_filtered.groupby(
        'Insurance_Provider'
    )['Billing_Amount'].mean().reset_index()
    billing_ins.columns = ['Insurance Provider', 'Avg Billing']
    fig3 = px.bar(
        billing_ins,
        x='Insurance Provider', y='Avg Billing',
        color='Insurance Provider',
        title="Average Billing by Insurance Provider"
    )
    st.plotly_chart(fig3, use_container_width=True)

# Billing by age group
with col4:
    st.subheader("🎂 Billing by Age Group")
    billing_age = df_filtered.groupby(
        'Age_Group'
    )['Billing_Amount'].mean().reset_index()
    billing_age.columns = ['Age Group', 'Avg Billing']
    fig4 = px.bar(
        billing_age,
        x='Age Group', y='Avg Billing',
        color='Age Group',
        title="Average Billing by Age Group"
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Billing histogram ──────────────────────────────────
st.markdown("---")
st.subheader("📈 Billing Amount Distribution")
fig5 = px.histogram(
    df_filtered,
    x='Billing_Amount',
    nbins=50,
    color='Billing_Category',
    title="Distribution of Billing Amounts",
    labels={'Billing_Amount': 'Billing Amount (₹)'}
)
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** | Zeptrax AI Internship Project")