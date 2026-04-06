# Customer Churn Analysis Project

## Project context
Goal: Analyze customer churn for a telecom company and identify key drivers.
Dataset: IBM Telco Customer Churn (Kaggle) — 7,043 rows, 21 columns.
Business question: Which customers are most likely to churn, and why?
Success metric: Identify top 3 churn drivers with supporting data.

## My background
I am a data analyst student building my first end-to-end project.
I know Python basics and am learning pandas, matplotlib, and scikit-learn.
Explain your reasoning when writing code — I want to learn, not just copy.

## Tech stack
- Language: Python 3.11
- Libraries: pandas, matplotlib, seaborn, scikit-learn
- Environment: Jupyter notebook or .py scripts
- Output folder: /outputs

## Coding rules
- Write clean, commented Python code
- Always print shape and head() after loading or transforming data
- Use snake_case for variable names
- Never hardcode file paths — use relative paths from project root
- Flag any PII columns before processing (e.g. customerID)

## Communication style
- Write stakeholder summaries in plain English — no jargon
- Lead with the insight, then the supporting data
- Use bullet points for findings, not paragraphs
- Keep executive summaries to one page maximum

## Safety rules
- Mask or drop customerID before any analysis step
- Do not write outputs containing raw customer identifiers
- Flag if any column looks like PII before proceeding

## Project structure
/data/raw        — original CSV (do not modify)
/data/clean      — processed files
/notebooks       — exploratory analysis
/outputs         — charts, summaries, final reports
/skills          — reusable Claude Code skill files
