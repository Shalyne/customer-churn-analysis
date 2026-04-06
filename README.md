# Customer Churn Analysis Pipeline

An end-to-end data analysis project identifying key churn drivers for a telecom company, built using Python and Claude Code.

---

## Project Overview

**Business question:** Which customers are most likely to churn, and why?

Analysed 7,043 customer records from the IBM Telco Customer Churn dataset to identify the top drivers of customer churn and produce actionable recommendations for a non-technical stakeholder audience.

**Key finding:** Month-to-month customers in their first 12 months churn at nearly 47% — the highest-risk segment and the biggest retention opportunity.

---

## Results

| Driver | Finding |
|---|---|
| Contract type | Month-to-month churn: 45.8% vs 2.5% on two-year plans |
| Customer tenure | 0–12 month customers churn at 47.4% |
| Churn reason | 624 customers left for a competitor (top reason) |
| Monthly charge | $66–90 band has the highest churn rate at 36.3% |

---

## Project Structure

```
customer-churn-analysis/
├── notebooks/
│   ├── 01_data_cleaning.py          # Load, clean, validate and save dataset
│   ├── 02_exploratory_analysis.py   # Identify churn drivers, generate charts
│   └── 03_stakeholder_summary.py    # Write executive summary from findings
├── outputs/
│   ├── chart1_contract_churn.png
│   ├── chart2_tenure_churn.png
│   ├── chart3_churn_reasons.png
│   ├── chart4_charge_churn.png
│   └── stakeholder_summary.txt
├── skills/
│   ├── data-cleaning/SKILL.md       # Reusable Claude Code data cleaning workflow
│   └── stakeholder-summary/SKILL.md # Reusable Claude Code summary template
├── CLAUDE.md                        # Project context for Claude Code sessions
└── README.md
```

---

## How to Run

**1. Clone the repo**
```bash
git clone https://github.com/Shalyne/customer-churn-analysis.git
cd customer-churn-analysis
```

**2. Install dependencies**
```bash
pip install pandas matplotlib
```

**3. Add the dataset**

Download the [IBM Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) from Kaggle and save it as:
```
data/raw/telco_churn.csv
```

**4. Run the pipeline**
```bash
python notebooks/01_data_cleaning.py
python notebooks/02_exploratory_analysis.py
python notebooks/03_stakeholder_summary.py
```

Charts and the executive summary will be saved to `/outputs`.

---

## What the Pipeline Does

### 01 — Data Cleaning
- Loads and inspects the raw dataset (7,043 rows × 50 columns)
- Flags and removes 7 PII columns (Customer ID, location data) per data governance rules
- Fixes data types and converts the churn target to binary (0/1)
- Documents decisions about meaningful nulls vs data errors
- Validates output against a 5-point checklist before saving

### 02 — Exploratory Analysis
- Calculates churn rate by contract type, tenure band, monthly charge band
- Extracts and ranks top churn reasons from self-reported customer data
- Generates 4 annotated charts saved to `/outputs`
- Prints a structured analysis summary with key numbers

### 03 — Stakeholder Summary
- Applies the stakeholder-summary skill structure
- Leads with the headline finding, not the method
- Includes business impact, 4 key findings, one recommendation, and a methodology note
- Saves a plain-text report to `/outputs/stakeholder_summary.txt`

---

## Claude Code Integration

This project was built using [Claude Code](https://claude.ai/code) with two reusable skills:

**`data-cleaning` skill** — A step-by-step workflow Claude follows automatically when asked to clean a dataset. Covers PII flagging, type fixing, null handling, validation checklist, and safe file saving.

**`stakeholder-summary` skill** — A structured template Claude uses to turn analysis findings into plain-English business summaries. Enforces insight-first writing, a one-recommendation rule, and a plain-language methodology note.

The `CLAUDE.md` file gives Claude project context at the start of every session — dataset details, tech stack, coding rules, communication style, and safety requirements — so outputs are consistent across sessions and teammates.

---

## Skills

`Python` `pandas` `matplotlib` `data cleaning` `exploratory data analysis` `data governance` `PII handling` `stakeholder communication` `Claude Code` `prompt engineering` `AI-assisted workflows`

---

## Dataset

IBM Telco Customer Churn — available on [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn). Not included in this repo.
