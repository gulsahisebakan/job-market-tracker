import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

# ── 1. DEFINE JOB DATA ────────────────────────────────────────────────────────
# Real job titles you'd find on LinkedIn or Indeed
job_titles = [
    "Data Analyst", "Senior Data Analyst", "Junior Data Analyst",
    "Business Intelligence Analyst", "Data Scientist", "ML Engineer",
    "Data Engineer", "Analytics Engineer", "Product Analyst",
    "Marketing Analyst", "Financial Analyst", "Operations Analyst"
]

companies = [
    "TechCorp", "DataSolutions Inc", "FinanceHub", "RetailGiant",
    "HealthTech", "StartupXYZ", "ConsultingPro", "EcommerceCo",
    "BankingGroup", "MediaCorp", "LogisticsPro", "InsurancePlus",
    "CloudSystems", "AIVentures", "GrowthMetrics"
]

locations = [
    "New York, NY", "San Francisco, CA", "Austin, TX", "Seattle, WA",
    "Chicago, IL", "Boston, MA", "Los Angeles, CA", "Remote",
    "Atlanta, GA", "Denver, CO", "Miami, FL", "London, UK"
]

# Skills that appear in real data analyst job descriptions
skill_pool = [
    "Python", "SQL", "Excel", "Tableau", "Power BI",
    "R", "Statistics", "Machine Learning", "pandas",
    "NumPy", "Scikit-learn", "Data Visualization",
    "ETL", "Spark", "Airflow", "dbt", "Looker",
    "Google Analytics", "A/B Testing", "Communication",
    "Storytelling", "Git", "AWS", "Azure", "Snowflake"
]

# Salary ranges by seniority
salary_ranges = {
    "Junior":   (45000,  75000),
    "Mid":      (75000,  110000),
    "Senior":   (110000, 160000),
    "Lead":     (140000, 190000),
}

def get_seniority(title):
    """Figure out seniority level from job title"""
    if "Junior" in title or "Jr" in title:
        return "Junior"
    elif "Senior" in title or "Sr" in title or "Lead" in title:
        return "Senior"
    elif "Manager" in title or "Director" in title:
        return "Lead"
    else:
        return "Mid"

def generate_job_description(title, skills):
    """Generate a realistic job description paragraph"""
    templates = [
        f"We are looking for a {title} to join our growing team. "
        f"The ideal candidate will have experience with {', '.join(skills[:3])} "
        f"and a strong understanding of {', '.join(skills[3:5])}. "
        f"You will work closely with stakeholders to deliver data-driven insights.",

        f"As a {title}, you will be responsible for building dashboards and reports. "
        f"Required skills include {', '.join(skills[:4])}. "
        f"Experience with {', '.join(skills[4:6])} is a plus. "
        f"Strong communication and storytelling skills are essential.",

        f"Join our data team as a {title}. "
        f"You will use {', '.join(skills[:3])} daily to analyze business performance. "
        f"Familiarity with {', '.join(skills[3:5])} preferred. "
        f"We value candidates who can turn complex data into clear business decisions.",
    ]
    return random.choice(templates)

# ── 2. GENERATE JOB POSTINGS ──────────────────────────────────────────────────
jobs = []
start_date = datetime(2024, 1, 1)

for i in range(500):  # Generate 500 job postings
    title = random.choice(job_titles)
    seniority = get_seniority(title)
    low, high = salary_ranges[seniority]
    salary = random.randint(low, high)

    # Each job requires 4-8 random skills
    num_skills = random.randint(4, 8)
    required_skills = random.sample(skill_pool, num_skills)

    # Post date spread across 12 months
    days_offset = random.randint(0, 364)
    post_date = start_date + timedelta(days=days_offset)

    jobs.append({
        "job_id":      i + 1,
        "title":       title,
        "company":     random.choice(companies),
        "location":    random.choice(locations),
        "seniority":   seniority,
        "salary":      salary,
        "skills":      ", ".join(required_skills),
        "description": generate_job_description(title, required_skills),
        "post_date":   post_date.strftime("%Y-%m-%d"),
        "month":       post_date.strftime("%Y-%m"),
    })

# ── 3. SAVE TO CSV ────────────────────────────────────────────────────────────
df = pd.DataFrame(jobs)
df.to_csv("jobs.csv", index=False)

print(f"✅ Generated {len(df)} job postings")
print(f"📅 Date range: {df['post_date'].min()} to {df['post_date'].max()}")
print(f"💰 Average salary: ${df['salary'].mean():,.0f}")
print(f"🏢 Unique companies: {df['company'].nunique()}")
print(f"\nSeniority breakdown:")
print(df['seniority'].value_counts())
print(f"\nTop 5 rows:")
print(df[['title', 'company', 'location', 'salary', 'seniority']].head())

