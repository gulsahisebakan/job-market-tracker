import pandas as pd
import sqlite3
from collections import Counter

# ── 1. LOAD DATA ──────────────────────────────────────────────────────────────
df = pd.read_csv("jobs.csv")
df["post_date"] = pd.to_datetime(df["post_date"])

print(f"✅ Loaded {len(df)} job postings\n")

# ── 2. SKILL EXTRACTION ───────────────────────────────────────────────────────
# Define the skills we want to track
# This is our keyword matching approach — simple but very effective
SKILLS = [
    "Python", "SQL", "Excel", "Tableau", "Power BI",
    "R", "Statistics", "Machine Learning", "pandas",
    "NumPy", "Scikit-learn", "Data Visualization",
    "ETL", "Spark", "Airflow", "dbt", "Looker",
    "Google Analytics", "A/B Testing", "Communication",
    "Storytelling", "Git", "AWS", "Azure", "Snowflake"
]

def extract_skills(text):
    """
    Check which skills from our list appear in a job description.
    This is keyword matching — we scan the text for each skill name.
    Real companies use NLP for this, but keyword matching works great
    for structured job posting data.
    """
    found = []
    text_lower = str(text).lower()
    for skill in SKILLS:
        if skill.lower() in text_lower:
            found.append(skill)
    return found

# Apply skill extraction to every job description
df["extracted_skills"] = df["description"].apply(extract_skills)

# Also extract from the skills column directly
df["all_skills"] = df.apply(
    lambda row: list(set(
        extract_skills(row["description"]) +
        [s.strip() for s in str(row["skills"]).split(",")]
    )), axis=1
)

print("🔍 Skill extraction complete")

# ── 3. SKILL FREQUENCY ANALYSIS ──────────────────────────────────────────────
# Count how many times each skill appears across all job postings
all_skills_flat = [skill for skills in df["all_skills"] for skill in skills]
skill_counts = Counter(all_skills_flat)

# Convert to DataFrame for easy analysis
skills_df = pd.DataFrame(
    skill_counts.most_common(),
    columns=["skill", "count"]
)
skills_df["percentage"] = (skills_df["count"] / len(df) * 100).round(1)

print("\n📊 Top 15 Most In-Demand Skills:")
print(skills_df.head(15).to_string(index=False))

# ── 4. SALARY ANALYSIS ───────────────────────────────────────────────────────
print("\n💰 Average Salary by Seniority:")
salary_by_seniority = df.groupby("seniority")["salary"].agg(["mean", "min", "max"])
salary_by_seniority.columns = ["avg_salary", "min_salary", "max_salary"]
salary_by_seniority = salary_by_seniority.round(0).astype(int)
print(salary_by_seniority)

print("\n💰 Average Salary by Job Title:")
salary_by_title = df.groupby("title")["salary"].mean().sort_values(ascending=False)
print(salary_by_title.apply(lambda x: f"${x:,.0f}"))

# ── 5. LOCATION ANALYSIS ─────────────────────────────────────────────────────
print("\n📍 Top Locations by Job Count:")
location_counts = df["location"].value_counts().head(10)
print(location_counts)

# ── 6. MONTHLY TRENDS ────────────────────────────────────────────────────────
print("\n📅 Job Postings by Month:")
monthly = df.groupby("month").size().reset_index(name="job_count")
print(monthly.to_string(index=False))

# ── 7. SAVE TO SQLITE DATABASE ───────────────────────────────────────────────
# SQLite is a lightweight database that lives in a single file
# This is how real pipelines store processed data for dashboards to read
conn = sqlite3.connect("jobs.db")

# Save main jobs table
df.drop(columns=["extracted_skills", "all_skills"]).to_sql(
    "jobs", conn, if_exists="replace", index=False
)

# Save skills frequency table
skills_df.to_sql("skill_counts", conn, if_exists="replace", index=False)

# Save salary analysis
salary_by_seniority.reset_index().to_sql(
    "salary_by_seniority", conn, if_exists="replace", index=False
)

# Save monthly trends
monthly.to_sql("monthly_trends", conn, if_exists="replace", index=False)

conn.close()

print("\n💾 All data saved to jobs.db database")
print("✅ Analysis complete! Ready to build the dashboard.")