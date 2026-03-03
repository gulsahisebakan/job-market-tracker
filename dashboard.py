import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sqlite3

# ── 1. PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Job Market Pulse Tracker",
    page_icon="📊",
    layout="wide"
)

# ── 2. LOAD DATA FROM DATABASE ────────────────────────────────────────────────
# This function loads data from our SQLite database
# @st.cache_data means Streamlit remembers the result so it
# doesn't reload from the database every time you interact with the dashboard
@st.cache_data
def load_data():
    conn = sqlite3.connect("jobs.db")
    jobs        = pd.read_sql("SELECT * FROM jobs", conn)
    skills      = pd.read_sql("SELECT * FROM skill_counts", conn)
    salaries    = pd.read_sql("SELECT * FROM salary_by_seniority", conn)
    monthly     = pd.read_sql("SELECT * FROM monthly_trends", conn)
    conn.close()
    return jobs, skills, salaries, monthly

jobs_df, skills_df, salary_df, monthly_df = load_data()

# ── 3. HEADER ─────────────────────────────────────────────────────────────────
st.title("📊 Job Market Pulse Tracker")
st.markdown("*Real-time insights into data analyst job market trends*")
st.divider()

# ── 4. SIDEBAR FILTERS ────────────────────────────────────────────────────────
# Streamlit makes sidebars incredibly easy
st.sidebar.title("🔍 Filters")

# Seniority filter
seniority_options = ["All"] + sorted(jobs_df["seniority"].unique().tolist())
selected_seniority = st.sidebar.selectbox("Seniority Level", seniority_options)

# Location filter
location_options = ["All"] + sorted(jobs_df["location"].unique().tolist())
selected_location = st.sidebar.selectbox("Location", location_options)

# Salary range filter
min_sal = int(jobs_df["salary"].min())
max_sal = int(jobs_df["salary"].max())
salary_range = st.sidebar.slider(
    "Salary Range ($)",
    min_value=min_sal,
    max_value=max_sal,
    value=(min_sal, max_sal),
    step=5000
)

# Apply filters
filtered_df = jobs_df.copy()
if selected_seniority != "All":
    filtered_df = filtered_df[filtered_df["seniority"] == selected_seniority]
if selected_location != "All":
    filtered_df = filtered_df[filtered_df["location"] == selected_location]
filtered_df = filtered_df[
    (filtered_df["salary"] >= salary_range[0]) &
    (filtered_df["salary"] <= salary_range[1])
]

# ── 5. KPI CARDS ──────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Jobs",        f"{len(filtered_df):,}")
col2.metric("Avg Salary",        f"${filtered_df['salary'].mean():,.0f}")
col3.metric("Companies Hiring",  f"{filtered_df['company'].nunique()}")
col4.metric("Locations",         f"{filtered_df['location'].nunique()}")

st.divider()

# ── 6. CHARTS ROW 1 ───────────────────────────────────────────────────────────
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("🛠️ Most In-Demand Skills")
    top_skills = skills_df.head(15)
    fig_skills = px.bar(
        top_skills,
        x="count", y="skill",
        orientation="h",
        color="count",
        color_continuous_scale="teal",
        labels={"count": "Job Postings", "skill": "Skill"}
    )
    fig_skills.update_layout(
        showlegend=False,
        coloraxis_showscale=False,
        yaxis={"categoryorder": "total ascending"}
    )
    st.plotly_chart(fig_skills, use_container_width=True)

with col_right:
    st.subheader("💰 Salary by Seniority")
    fig_salary = px.bar(
        salary_df,
        x="seniority", y="avg_salary",
        color="seniority",
        color_discrete_sequence=px.colors.qualitative.Set2,
        labels={"avg_salary": "Average Salary ($)", "seniority": "Level"},
        text="avg_salary"
    )
    fig_salary.update_traces(
        texttemplate="$%{text:,.0f}",
        textposition="outside"
    )
    fig_salary.update_layout(showlegend=False)
    st.plotly_chart(fig_salary, use_container_width=True)

# ── 7. CHARTS ROW 2 ───────────────────────────────────────────────────────────
col_left2, col_right2 = st.columns(2)

with col_left2:
    st.subheader("📅 Monthly Job Posting Trends")
    fig_monthly = px.line(
        monthly_df, x="month", y="job_count",
        markers=True,
        labels={"job_count": "Jobs Posted", "month": "Month"},
        color_discrete_sequence=["#00b4d8"]
    )
    fig_monthly.update_traces(marker=dict(size=8))
    st.plotly_chart(fig_monthly, use_container_width=True)

with col_right2:
    st.subheader("📍 Jobs by Location")
    location_counts = filtered_df["location"].value_counts().reset_index()
    location_counts.columns = ["location", "count"]
    fig_location = px.bar(
        location_counts,
        x="count", y="location",
        orientation="h",
        color="count",
        color_continuous_scale="blues",
        labels={"count": "Job Count", "location": "Location"}
    )
    fig_location.update_layout(
        coloraxis_showscale=False,
        yaxis={"categoryorder": "total ascending"}
    )
    st.plotly_chart(fig_location, use_container_width=True)

# ── 8. SALARY BY JOB TITLE ───────────────────────────────────────────────────
st.subheader("💼 Average Salary by Job Title")
title_salary = filtered_df.groupby("title")["salary"].mean().reset_index()
title_salary.columns = ["title", "avg_salary"]
title_salary = title_salary.sort_values("avg_salary", ascending=True)

fig_title = px.bar(
    title_salary,
    x="avg_salary", y="title",
    orientation="h",
    color="avg_salary",
    color_continuous_scale="viridis",
    labels={"avg_salary": "Average Salary ($)", "title": "Job Title"},
    text="avg_salary"
)
fig_title.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
fig_title.update_layout(coloraxis_showscale=False)
st.plotly_chart(fig_title, use_container_width=True)

# ── 9. RAW DATA TABLE ─────────────────────────────────────────────────────────
st.subheader("📋 Job Listings")
st.dataframe(
    filtered_df[["title", "company", "location", "seniority", "salary", "skills", "post_date"]]
    .sort_values("salary", ascending=False)
    .reset_index(drop=True),
    use_container_width=True,
    height=400
)

# ── 10. SKILL GAP ANALYZER ───────────────────────────────────────────────────
st.divider()
st.subheader("🎯 Personal Skill Gap Analyzer")
st.markdown("*Enter your skills to see how you match against the job market*")

user_skills_input = st.text_input(
    "Enter your skills (comma separated)",
    placeholder="e.g. Python, SQL, Excel, Tableau"
)

if user_skills_input:
    user_skills = [s.strip() for s in user_skills_input.split(",")]
    all_market_skills = skills_df["skill"].tolist()

    matched = [s for s in user_skills if s in all_market_skills]
    missing = [s for s in all_market_skills[:15] if s not in user_skills]

    col_a, col_b = st.columns(2)
    with col_a:
        st.success(f"✅ Skills you have ({len(matched)}): {', '.join(matched) if matched else 'None matched'}")
    with col_b:
        st.warning(f"⚠️ Top skills to learn: {', '.join(missing[:5])}")