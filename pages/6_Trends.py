import streamlit as st
import pandas as pd
import plotly.express as px

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="Trends", page_icon="📈", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    df['Date_of_Admission'] = pd.to_datetime(df['Date_of_Admission'])
    df['Discharge_Date']    = pd.to_datetime(df['Discharge_Date'])
    return df

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("📈 Admission Trends")
st.markdown("---")

# ── Filters ────────────────────────────────────────────
st.sidebar.header("🔍 Filters")
season = st.sidebar.multiselect(
    "Select Season",
    options = df['Admission_Season'].unique(),
    default = df['Admission_Season'].unique()
)
condition = st.sidebar.multiselect(
    "Select Medical Condition",
    options = df['Medical_Condition'].unique(),
    default = df['Medical_Condition'].unique()
)
year = st.sidebar.multiselect(
    "Select Year",
    options = sorted(df['Admission_Year'].unique()),
    default = sorted(df['Admission_Year'].unique())
)

df_filtered = df[
    (df['Admission_Season'].isin(season)) &
    (df['Medical_Condition'].isin(condition)) &
    (df['Admission_Year'].isin(year))
]

# ── KPI Metrics ────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Total Admissions",  f"{len(df_filtered):,}")
col2.metric("Years Covered",     f"{df_filtered['Admission_Year'].nunique()}")
col3.metric("Avg Monthly Admissions",
            f"{len(df_filtered) // max(df_filtered['Admission_Month'].nunique(), 1):,}")

st.markdown("---")

# ── Row 1 ──────────────────────────────────────────────
col1, col2 = st.columns(2)

# Monthly trend
with col1:
    st.subheader("📅 Monthly Admission Trend")
    monthly = df_filtered.groupby(
        ['Admission_Year', 'Admission_Month']
    ).size().reset_index(name='Admissions')
    monthly['Date'] = pd.to_datetime(
        monthly[['Admission_Year', 'Admission_Month']].assign(Day=1).rename(
            columns={'Admission_Year': 'year', 'Admission_Month': 'month'}
        )
    )
    fig1 = px.line(
        monthly,
        x='Date', y='Admissions',
        title="Monthly Admission Trends Over Time",
        markers=True
    )
    st.plotly_chart(fig1, use_container_width=True)

# Season distribution
with col2:
    st.subheader("🌸 Admissions by Season")
    season_counts = df_filtered['Admission_Season'].value_counts().reset_index()
    season_counts.columns = ['Season', 'Count']
    fig2 = px.bar(
        season_counts,
        x='Season', y='Count',
        color='Season',
        color_discrete_map={
            'Winter': '#636EFA',
            'Spring': '#00CC96',
            'Summer': '#FFA500',
            'Autumn': '#EF553B'
        },
        title="Admissions by Season"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2 ──────────────────────────────────────────────
col3, col4 = st.columns(2)

# Yearly trend
with col3:
    st.subheader("📆 Yearly Admissions")
    yearly = df_filtered.groupby(
        'Admission_Year'
    ).size().reset_index(name='Admissions')
    fig3 = px.bar(
        yearly,
        x='Admission_Year', y='Admissions',
        color='Admission_Year',
        title="Total Admissions by Year"
    )
    st.plotly_chart(fig3, use_container_width=True)

# Condition trend over years
with col4:
    st.subheader("🦠 Condition Trend by Year")
    cond_year = df_filtered.groupby(
        ['Admission_Year', 'Medical_Condition']
    ).size().reset_index(name='Count')
    fig4 = px.line(
        cond_year,
        x='Admission_Year', y='Count',
        color='Medical_Condition',
        title="Medical Condition Trends Over Years",
        markers=True
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Stay trend ─────────────────────────────────────────
st.markdown("---")
st.subheader("⏱️ Average Length of Stay by Season")
stay_season = df_filtered.groupby(
    'Admission_Season'
)['Length_of_Stay'].mean().reset_index()
stay_season.columns = ['Season', 'Avg Stay (Days)']
fig5 = px.bar(
    stay_season,
    x='Season', y='Avg Stay (Days)',
    color='Season',
    color_discrete_map={
        'Winter': '#636EFA',
        'Spring': '#00CC96',
        'Summer': '#FFA500',
        'Autumn': '#EF553B'
    },
    title="Average Length of Stay by Season"
)
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** | Zeptrax AI Internship Project")