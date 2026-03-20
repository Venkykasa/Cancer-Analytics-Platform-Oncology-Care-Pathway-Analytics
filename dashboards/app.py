import os
import streamlit as st
import snowflake.connector
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)
st.write("PASSWORD:", os.getenv("SNOWFLAKE_PASSWORD"))

st.set_page_config(
    page_title="Cancer Analytics Platform",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
html, body, [class*="css"], .stApp, .stMarkdown, .stDataFrame, .stTable,
div, p, span, label, input, textarea, button, select, option, h1, h2, h3, h4, h5, h6 {
    font-family: "Times New Roman", Times, serif !important;
}

.stApp {
    background-color: #f4f7fb;
}

.block-container {
    padding-top: 0.35rem !important;
    padding-bottom: 0.5rem !important;
    padding-left: 0.7rem !important;
    padding-right: 0.7rem !important;
    max-width: 100% !important;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%) !important;
    border-right: 1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 0.8rem !important;
    padding-left: 0.8rem !important;
    padding-right: 0.8rem !important;
}

.sidebar-title {
    color: #f8fafc;
    font-size: 22px;
    font-weight: 800;
    margin-bottom: 0.5rem;
}

.sidebar-footer {
    margin-top: 18px;
    padding-top: 10px;
    border-top: 1px solid rgba(255,255,255,0.15);
    color: #f8fafc;
    line-height: 1.5;
}

section[data-testid="stSidebar"] label {
    color: #e2e8f0 !important;
    font-weight: 700 !important;
    font-size: 13px !important;
}

div[data-baseweb="select"] > div {
    min-height: 34px !important;
    font-size: 13px !important;
    background-color: #1e293b !important;
    color: #f8fafc !important;
    border: 1px solid #334155 !important;
    border-radius: 8px !important;
}

div[data-baseweb="select"] svg {
    fill: #f8fafc !important;
}

div[data-testid="metric-container"] {
    background: linear-gradient(135deg, #7c3aed, #ec4899);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 10px 12px !important;
    border-radius: 12px;
    box-shadow: 0 3px 10px rgba(0,0,0,0.06);
}

div[data-testid="metric-container"] label {
    color: #f8fafc !important;
    font-weight: 700 !important;
    font-size: 12px !important;
}

div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 22px !important;
    font-weight: 800 !important;
}

.main-banner {
    background: linear-gradient(90deg, #1d4ed8 0%, #2563eb 45%, #7c3aed 100%);
    border-radius: 14px;
    padding: 14px 18px;
    margin-bottom: 0.6rem;
    box-shadow: 0 4px 12px rgba(0,0,0,0.10);
}

.main-banner h1 {
    color: white;
    margin: 0;
    text-align: center;
    font-size: 33px;
    font-weight: 800;
}

.main-banner p {
    color: #e5e7eb;
    margin: 4px 0 0 0;
    text-align: center;
    font-size: 14px;
    font-weight: 500;
}

.small-note {
    color: #475569;
    font-size: 12px;
    margin-top: -0.15rem;
    margin-bottom: 0.25rem;
}

h3 {
    margin-bottom: 0.2rem !important;
}

div[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

.element-container {
    margin-bottom: 0.35rem !important;
}

hr {
    margin-top: 0.3rem !important;
    margin-bottom: 0.3rem !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-banner">
    <h1>🩺 Cancer Analytics Platform</h1>
    <p>Oncology Care Pathway Analytics Dashboard</p>
</div>
""", unsafe_allow_html=True)

@st.cache_resource
def get_connection():
    return snowflake.connector.connect(
        user="reddyvenky797",
        password="BEpzAWM8bRhTqks",
        account="ymwdrfa-un23440",
        warehouse="COMPUTE_WH",
        database="CANCER_ANALYTICS",
        schema="SEMANTIC",
        role="ACCOUNTADMIN"
    )

@st.cache_data(ttl=300)
def run_query(query: str) -> pd.DataFrame:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query)
    df = cur.fetch_pandas_all()
    cur.close()
    return df

base_df = run_query("""
SELECT
    patient_id,
    age,
    gender,
    country_region,
    cancer_type,
    cancer_stage,
    year,
    treatment_cost_usd,
    survival_years,
    target_severity_score
FROM cancer_analytics_view
""")

st.sidebar.markdown("<div class='sidebar-title'>🎛 Filters</div>", unsafe_allow_html=True)

year_options = ["All"] + sorted(base_df["YEAR"].dropna().astype(int).unique().tolist())
country_options = ["All"] + sorted(base_df["COUNTRY_REGION"].dropna().unique().tolist())
cancer_options = ["All"] + sorted(base_df["CANCER_TYPE"].dropna().unique().tolist())
stage_options = ["All"] + sorted(base_df["CANCER_STAGE"].dropna().unique().tolist())

selected_year = st.sidebar.selectbox("Year", year_options, index=0)
selected_country = st.sidebar.selectbox("Country", country_options, index=0)
selected_cancer = st.sidebar.selectbox("Cancer Type", cancer_options, index=0)
selected_stage = st.sidebar.selectbox("Cancer Stage", stage_options, index=0)
top_n = st.sidebar.selectbox("Top N for charts", [5, 10, 15], index=1)


filtered_df = base_df.copy()

if selected_year != "All":
    filtered_df = filtered_df[filtered_df["YEAR"] == selected_year]

if selected_country != "All":
    filtered_df = filtered_df[filtered_df["COUNTRY_REGION"] == selected_country]

if selected_cancer != "All":
    filtered_df = filtered_df[filtered_df["CANCER_TYPE"] == selected_cancer]

if selected_stage != "All":
    filtered_df = filtered_df[filtered_df["CANCER_STAGE"] == selected_stage]

year_filter = ""
if selected_year != "All":
    year_filter = f" AND YEAR(visit_date) = {int(selected_year)} "

cancer_filter = ""
if selected_cancer != "All":
    safe_cancer = str(selected_cancer).replace("'", "''")
    cancer_filter = f" AND cancer_type = '{safe_cancer}' "

provider_df = run_query(f"""
SELECT
    p.provider_name,
    p.specialty,
    p.hospital,
    COUNT(*) AS total_encounters
FROM cancer_analytics.dw.fact_encounter f
JOIN cancer_analytics.dw.dim_provider p
    ON f.provider_key = p.provider_key
WHERE 1=1
{year_filter}
GROUP BY p.provider_name, p.specialty, p.hospital
ORDER BY total_encounters DESC
LIMIT {top_n}
""")

billing_df = run_query(f"""
SELECT
    b.insurance_provider,
    SUM(b.billed_amount) AS total_billed_amount,
    SUM(b.paid_amount) AS total_paid_amount
FROM cancer_analytics.dw.fact_billing b
JOIN cancer_analytics.dw.fact_encounter e
    ON b.encounter_id = e.encounter_id
WHERE 1=1
{year_filter}
GROUP BY b.insurance_provider
ORDER BY total_billed_amount DESC
LIMIT {top_n}
""")

treatment_df = run_query(f"""
SELECT
    cancer_type,
    treatment_type,
    treatment_count,
    avg_treatment_cost
FROM vw_treatment_analysis
WHERE 1=1
{cancer_filter}
ORDER BY treatment_count DESC
LIMIT {top_n}
""")

encounter_df = run_query(f"""
SELECT
    visit_type,
    COUNT(*) AS total_visits
FROM cancer_analytics.dw.fact_encounter
WHERE 1=1
{year_filter}
GROUP BY visit_type
ORDER BY total_visits DESC
""")

total_patients = filtered_df["PATIENT_ID"].nunique()
avg_treatment_cost = round(filtered_df["TREATMENT_COST_USD"].mean(), 2) if not filtered_df.empty else 0
avg_survival = round(filtered_df["SURVIVAL_YEARS"].mean(), 2) if not filtered_df.empty else 0
avg_severity = round(filtered_df["TARGET_SEVERITY_SCORE"].mean(), 2) if not filtered_df.empty else 0

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Patients", f"{total_patients:,}")
m2.metric("Avg Treatment Cost", f"${avg_treatment_cost:,.2f}")
m3.metric("Avg Survival Years", f"{avg_survival}")
m4.metric("Avg Severity Score", f"{avg_severity}")

stage_dist = (
    filtered_df.groupby(["CANCER_TYPE", "CANCER_STAGE"], as_index=False)
    .size()
    .rename(columns={"size": "PATIENT_COUNT"})
    .sort_values("PATIENT_COUNT", ascending=False)
    .head(top_n)
)

if not stage_dist.empty:
    stage_dist["LABEL"] = stage_dist["CANCER_TYPE"] + " | " + stage_dist["CANCER_STAGE"]

provider_chart = provider_df.sort_values("TOTAL_ENCOUNTERS", ascending=False).head(top_n)
billing_chart = billing_df.copy().head(top_n)
treatment_chart = treatment_df.sort_values("TREATMENT_COUNT", ascending=False).head(top_n)
encounter_chart = encounter_df.copy()

st.subheader("Filtered Dataset Snapshot")
st.caption("This table helps users understand the actual records behind the dashboard.")

preview_cols = [
    "PATIENT_ID", "AGE", "GENDER", "COUNTRY_REGION", "CANCER_TYPE",
    "CANCER_STAGE", "YEAR", "TREATMENT_COST_USD", "SURVIVAL_YEARS",
    "TARGET_SEVERITY_SCORE"
]

if not filtered_df.empty:
    st.dataframe(
        filtered_df[preview_cols].head(15),
        use_container_width=True,
        height=210
    )
else:
    st.warning("No data available for the selected filters.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Cancer Stage Distribution")
    st.caption("Top cancer type and stage combinations based on patient count.")

    if not stage_dist.empty:
        fig1 = px.bar(
            stage_dist.sort_values("PATIENT_COUNT", ascending=True),
            x="PATIENT_COUNT",
            y="LABEL",
            orientation="h",
            text="PATIENT_COUNT",
            color="PATIENT_COUNT",
            color_continuous_scale="Turbo"
        )
        fig1.update_traces(textposition="outside")
        fig1.update_layout(
            height=330,
            margin=dict(l=10, r=10, t=20, b=10),
            xaxis_title="Patient Count",
            yaxis_title="Cancer Type | Stage",
            coloraxis_showscale=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(size=11)
        )
        fig1.update_yaxes(automargin=True)
        fig1.update_xaxes(showgrid=True, gridcolor="#e2e8f0")
        st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar": False})

        stage_table = stage_dist[["CANCER_TYPE", "CANCER_STAGE", "PATIENT_COUNT"]].copy()
        stage_table.columns = ["Cancer Type", "Cancer Stage", "Patient Count"]
        st.dataframe(stage_table, use_container_width=True, height=180)
    else:
        st.warning("No stage data available.")

with col2:
    st.subheader("Provider Performance")
    st.caption("Top providers by number of encounters.")

    if not provider_chart.empty:
        fig2 = px.bar(
            provider_chart,
            x="PROVIDER_NAME",
            y="TOTAL_ENCOUNTERS",
            color="SPECIALTY",
            text="TOTAL_ENCOUNTERS",
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig2.update_traces(textposition="outside")
        fig2.update_layout(
            height=330,
            margin=dict(l=10, r=10, t=20, b=50),
            xaxis_title="Provider Name",
            yaxis_title="Total Encounters",
            legend_title="Specialty",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(size=11),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.01,
                xanchor="center",
                x=0.5,
                font=dict(size=10)
            )
        )
        fig2.update_xaxes(tickangle=-20, automargin=True)
        fig2.update_yaxes(showgrid=True, gridcolor="#e2e8f0")
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

        provider_table = provider_chart[["PROVIDER_NAME", "SPECIALTY", "HOSPITAL", "TOTAL_ENCOUNTERS"]].copy()
        provider_table.columns = ["Provider Name", "Specialty", "Hospital", "Total Encounters"]
        st.dataframe(provider_table, use_container_width=True, height=180)
    else:
        st.warning("No provider data available.")

col3, col4 = st.columns(2)

with col3:
    st.subheader("Billing Trends")
    st.caption("Comparison of billed amount and paid amount across insurance providers.")

    if not billing_chart.empty:
        fig3 = go.Figure()
        fig3.add_trace(go.Bar(
            name="Billed Amount",
            x=billing_chart["INSURANCE_PROVIDER"],
            y=billing_chart["TOTAL_BILLED_AMOUNT"],
            text=billing_chart["TOTAL_BILLED_AMOUNT"].round(0),
            textposition="outside",
            marker_color="#f97316"
        ))
        fig3.add_trace(go.Bar(
            name="Paid Amount",
            x=billing_chart["INSURANCE_PROVIDER"],
            y=billing_chart["TOTAL_PAID_AMOUNT"],
            text=billing_chart["TOTAL_PAID_AMOUNT"].round(0),
            textposition="outside",
            marker_color="#16a34a"
        ))
        fig3.update_layout(
            barmode="group",
            height=330,
            margin=dict(l=10, r=10, t=20, b=45),
            xaxis_title="Insurance Provider",
            yaxis_title="Amount (USD)",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(size=11),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.01,
                xanchor="center",
                x=0.5,
                font=dict(size=10)
            )
        )
        fig3.update_xaxes(tickangle=-15, automargin=True)
        fig3.update_yaxes(showgrid=True, gridcolor="#e2e8f0")
        st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar": False})

        billing_table = billing_chart[["INSURANCE_PROVIDER", "TOTAL_BILLED_AMOUNT", "TOTAL_PAID_AMOUNT"]].copy()
        billing_table.columns = ["Insurance Provider", "Total Billed Amount", "Total Paid Amount"]
        st.dataframe(billing_table, use_container_width=True, height=180)
    else:
        st.warning("No billing data available.")

with col4:
    st.subheader("Treatment Mix")
    st.caption("Most common treatments and their average treatment costs.")

    if not treatment_chart.empty:
        treatment_chart = treatment_chart.copy()
        treatment_chart["LABEL"] = treatment_chart["CANCER_TYPE"] + " | " + treatment_chart["TREATMENT_TYPE"]

        fig4 = px.bar(
            treatment_chart,
            x="LABEL",
            y="TREATMENT_COUNT",
            text="TREATMENT_COUNT",
            color="AVG_TREATMENT_COST",
            color_continuous_scale="Plasma"
        )
        fig4.update_traces(textposition="outside")
        fig4.update_layout(
            height=330,
            margin=dict(l=10, r=10, t=20, b=70),
            xaxis_title="Cancer Type | Treatment Type",
            yaxis_title="Treatment Count",
            coloraxis_colorbar_title="Avg Cost",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(size=11)
        )
        fig4.update_xaxes(tickangle=-35, automargin=True)
        fig4.update_yaxes(showgrid=True, gridcolor="#e2e8f0")
        st.plotly_chart(fig4, use_container_width=True, config={"displayModeBar": False})

        treatment_table = treatment_chart[["CANCER_TYPE", "TREATMENT_TYPE", "TREATMENT_COUNT", "AVG_TREATMENT_COST"]].copy()
        treatment_table.columns = ["Cancer Type", "Treatment Type", "Treatment Count", "Avg Treatment Cost"]
        st.dataframe(treatment_table, use_container_width=True, height=180)
    else:
        st.warning("No treatment data available.")

st.subheader("Encounter Volume")
st.caption("Distribution of visit types across encounters.")

if not encounter_chart.empty:
    encounter_col1, encounter_col2 = st.columns([1, 1])

    with encounter_col1:
        fig5 = px.pie(
            encounter_chart,
            names="VISIT_TYPE",
            values="TOTAL_VISITS",
            hole=0.45,
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig5.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )
        fig5.update_layout(
            height=340,
            margin=dict(l=10, r=10, t=20, b=10),
            showlegend=True,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(size=11)
        )
        st.plotly_chart(fig5, use_container_width=True, config={"displayModeBar": False})

    with encounter_col2:
        encounter_table = encounter_chart.copy()
        encounter_table.columns = ["Visit Type", "Total Visits"]
        encounter_table["Visit Share %"] = (
            encounter_table["Total Visits"] / encounter_table["Total Visits"].sum() * 100
        ).round(2)
        st.dataframe(encounter_table, use_container_width=True, height=220)

        st.markdown("### Quick Summary")
        top_visit = encounter_table.sort_values("Total Visits", ascending=False).iloc[0]
        st.info(
            f"Most frequent encounter type is **{top_visit['Visit Type']}** "
            f"with **{int(top_visit['Total Visits'])}** visits "
            f"({top_visit['Visit Share %']}%)."
        )
else:
    st.warning("No encounter data available.")

st.subheader("Detailed Analytical Tables")

tab1, tab2, tab3, tab4 = st.tabs([
    "Stage Summary",
    "Provider Summary",
    "Billing Summary",
    "Treatment Summary"
])

with tab1:
    if not stage_dist.empty:
        stage_table = stage_dist[["CANCER_TYPE", "CANCER_STAGE", "PATIENT_COUNT"]].copy()
        stage_table.columns = ["Cancer Type", "Cancer Stage", "Patient Count"]
        st.dataframe(stage_table, use_container_width=True, height=220)
    else:
        st.warning("No stage summary available.")

with tab2:
    if not provider_chart.empty:
        provider_table = provider_chart[["PROVIDER_NAME", "SPECIALTY", "HOSPITAL", "TOTAL_ENCOUNTERS"]].copy()
        provider_table.columns = ["Provider Name", "Specialty", "Hospital", "Total Encounters"]
        st.dataframe(provider_table, use_container_width=True, height=220)
    else:
        st.warning("No provider summary available.")

with tab3:
    if not billing_chart.empty:
        billing_table = billing_chart[["INSURANCE_PROVIDER", "TOTAL_BILLED_AMOUNT", "TOTAL_PAID_AMOUNT"]].copy()
        billing_table.columns = ["Insurance Provider", "Total Billed Amount", "Total Paid Amount"]
        st.dataframe(billing_table, use_container_width=True, height=220)
    else:
        st.warning("No billing summary available.")

with tab4:
    if not treatment_chart.empty:
        treatment_table = treatment_chart[["CANCER_TYPE", "TREATMENT_TYPE", "TREATMENT_COUNT", "AVG_TREATMENT_COST"]].copy()
        treatment_table.columns = ["Cancer Type", "Treatment Type", "Treatment Count", "Avg Treatment Cost"]
        st.dataframe(treatment_table, use_container_width=True, height=220)
    else:
        st.warning("No treatment summary available.")

st.sidebar.markdown("""
<div class="sidebar-footer">
    👨‍💻 <span style="color:#ffffff; font-weight:300;">Venkateswara Reddy Kasa</span><br>
</div>
""", unsafe_allow_html=True)