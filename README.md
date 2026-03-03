# 📊 Job Market Pulse Tracker

> An end-to-end data analytics pipeline that analyzes and visualizes job market trends for data analyst roles — built with Python, SQLite, and Streamlit.

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.54-red?logo=streamlit)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

## 📌 Project Overview
Generates 500 realistic job postings, extracts in-demand skills using keyword matching, stores processed data in SQLite, and presents insights through an interactive Streamlit dashboard with a personal skill gap analyzer.

## 🧠 How It Works
- `generate_jobs.py` — Generates 500 job postings across 12 titles, 15 companies, 12 locations
- `analyze_jobs.py` — Extracts skills, analyzes salaries, stores results in SQLite database
- `dashboard.py` — Interactive dashboard with filters, charts, and skill gap analyzer

## 📊 Key Insights
| Metric | Value |
|--------|-------|
| Most in-demand skill | R (100% of postings) |
| Highest paying role | Senior Data Analyst ($138,890 avg) |
| Junior → Senior salary jump | $59,877 → $138,890 (+132%) |

## 🛠️ Tech Stack
Python, Pandas, SQLite3, Streamlit, Plotly

## ⚙️ Setup
```bash
git clone https://github.com/gulsahisebakan/job-market-tracker.git
cd job-market-tracker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_jobs.py
python analyze_jobs.py
python -m streamlit run dashboard.py
```

## 🔮 Future Improvements
- Connect to real job APIs for live data
- Schedule daily runs with Airflow
- Deploy to Streamlit Cloud


## 📄 License
MIT License