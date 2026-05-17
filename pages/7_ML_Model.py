import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# ── Auth check ─────────────────────────────────────────
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login first!")
    st.stop()

# ── Page config ────────────────────────────────────────
st.set_page_config(page_title="ML Model", page_icon="🤖", layout="wide")

# ── Load data ──────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/featured_healthcare_data.csv")
    return df

@st.cache_data
def train_models():
    df = load_data()

    features = [
        'Age', 'Billing_Amount', 'Length_of_Stay',
        'Risk_Score', 'Admission_Month', 'Medical_Condition',
        'Gender', 'Admission_Type', 'Age_Group',
        'Risk_Category', 'Billing_Category'
    ]
    target = 'Readmission_Risk'

    df_model = df[features + [target]].copy()

    le = LabelEncoder()
    cat_cols = ['Medical_Condition', 'Gender', 'Admission_Type',
                'Age_Group', 'Risk_Category', 'Billing_Category']
    for col in cat_cols:
        df_model[col] = le.fit_transform(df_model[col].astype(str))

    X = df_model[features]
    y = df_model[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train models
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    rf_acc  = accuracy_score(y_test, rf_pred)

    lr = LogisticRegression(max_iter=1000, random_state=42)
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    lr_acc  = accuracy_score(y_test, lr_pred)

    # Feature importance
    importance_df = pd.DataFrame({
        'Feature'   : features,
        'Importance': rf.feature_importances_
    }).sort_values('Importance', ascending=False)

    # Confusion matrix
    cm = confusion_matrix(y_test, rf_pred)

    return rf_acc, lr_acc, importance_df, cm, X_test, y_test, rf

df = load_data()

# ── Header ─────────────────────────────────────────────
st.title("🤖 ML Model — Readmission Prediction")
st.markdown("---")

# ── Train models ───────────────────────────────────────
with st.spinner("Training ML models... please wait ⏳"):
    rf_acc, lr_acc, importance_df, cm, X_test, y_test, rf = train_models()

# ── KPI Metrics ────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("Random Forest Accuracy",     f"{rf_acc * 100:.2f}%")
col2.metric("Logistic Regression Accuracy", f"{lr_acc * 100:.2f}%")
col3.metric("Best Model",
            "Random Forest" if rf_acc > lr_acc else "Logistic Regression")
col4.metric("Test Records", f"{len(X_test):,}")

st.markdown("---")

# ── Row 1 ──────────────────────────────────────────────
col1, col2 = st.columns(2)

# Feature importance chart
with col1:
    st.subheader("📊 Feature Importance")
    fig1 = px.bar(
        importance_df,
        x='Importance', y='Feature',
        orientation='h',
        color='Importance',
        color_continuous_scale='Blues',
        title="Feature Importance (Random Forest)"
    )
    st.plotly_chart(fig1, use_container_width=True)

# Confusion matrix
with col2:
    st.subheader("🔢 Confusion Matrix")
    cm_df = pd.DataFrame(
        cm,
        index  = ['Actual: No Risk', 'Actual: At Risk'],
        columns= ['Predicted: No Risk', 'Predicted: At Risk']
    )
    fig2 = px.imshow(
        cm_df,
        text_auto=True,
        color_continuous_scale='Blues',
        title="Confusion Matrix (Random Forest)"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Model comparison ───────────────────────────────────
st.markdown("---")
st.subheader("🏆 Model Comparison")
comparison_df = pd.DataFrame({
    'Model'   : ['Random Forest', 'Logistic Regression'],
    'Accuracy': [rf_acc * 100, lr_acc * 100]
})
fig3 = px.bar(
    comparison_df,
    x='Model', y='Accuracy',
    color='Model',
    title="Model Accuracy Comparison",
    text='Accuracy',
    color_discrete_map={
        'Random Forest'      : '#636EFA',
        'Logistic Regression': '#EF553B'
    }
)
fig3.update_traces(texttemplate='%{text:.2f}%', textposition='outside')
st.plotly_chart(fig3, use_container_width=True)

# ── Live prediction ────────────────────────────────────
st.markdown("---")
st.subheader("🔮 Live Patient Readmission Prediction")
st.markdown("Enter patient details below to predict readmission risk:")

col1, col2, col3 = st.columns(3)

with col1:
    age            = st.slider("Patient Age", 18, 90, 45)
    billing_amount = st.number_input("Billing Amount (₹)", 5000, 150000, 50000)
    length_of_stay = st.slider("Length of Stay (days)", 1, 30, 7)
    risk_score     = st.slider("Risk Score", 1, 8, 4)

with col2:
    admission_month = st.selectbox("Admission Month", list(range(1, 13)))
    medical_condition = st.selectbox("Medical Condition",
        ['Diabetes', 'Hypertension', 'Heart Disease',
         'Asthma', 'Obesity', 'Cancer', 'Arthritis'])
    gender = st.selectbox("Gender", ['Male', 'Female'])

with col3:
    admission_type  = st.selectbox("Admission Type",
                                   ['Elective', 'Emergency', 'Urgent'])
    age_group       = st.selectbox("Age Group",
                                   ['Child', 'Young Adult', 'Middle Age', 'Senior'])
    risk_category   = st.selectbox("Risk Category",
                                   ['Low Risk', 'Medium Risk', 'High Risk'])
    billing_category= st.selectbox("Billing Category", ['Low', 'Medium', 'High'])

if st.button("🔮 Predict Readmission Risk", use_container_width=True):

    le = LabelEncoder()
    input_data = pd.DataFrame([{
        'Age'              : age,
        'Billing_Amount'   : billing_amount,
        'Length_of_Stay'   : length_of_stay,
        'Risk_Score'       : risk_score,
        'Admission_Month'  : admission_month,
        'Medical_Condition': le.fit_transform([medical_condition])[0],
        'Gender'           : le.fit_transform([gender])[0],
        'Admission_Type'   : le.fit_transform([admission_type])[0],
        'Age_Group'        : le.fit_transform([age_group])[0],
        'Risk_Category'    : le.fit_transform([risk_category])[0],
        'Billing_Category' : le.fit_transform([billing_category])[0]
    }])

    prediction = rf.predict(input_data)[0]
    probability = rf.predict_proba(input_data)[0][1] * 100

    st.markdown("---")
    if prediction == 1:
        st.error(f"🔴 **HIGH READMISSION RISK** — Probability: {probability:.1f}%")
        st.warning("⚠️ This patient is likely to be readmitted. Immediate follow-up recommended!")
    else:
        st.success(f"🟢 **LOW READMISSION RISK** — Probability: {probability:.1f}%")
        st.info("✅ This patient has low readmission risk. Standard follow-up recommended.")

st.markdown("---")
st.markdown("**🏥 Healthcare Analytics System** | Zeptrax AI Internship Project")