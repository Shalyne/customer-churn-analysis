# 02_exploratory_analysis.py
# Customer Churn Analysis — Step 2: Exploratory Analysis
# Goal: Find the top churn drivers from the clean dataset

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import os

# ── Setup ─────────────────────────────────────────────────────────────────────
CLEAN_PATH  = 'data/clean/telco_clean.csv'
OUTPUT_PATH = 'outputs/'
os.makedirs(OUTPUT_PATH, exist_ok=True)

plt.rcParams['figure.dpi']      = 150
plt.rcParams['font.family']     = 'sans-serif'
plt.rcParams['axes.spines.top']    = False
plt.rcParams['axes.spines.right']  = False

df = pd.read_csv(CLEAN_PATH)
print(f"Loaded clean data: {df.shape[0]:,} rows × {df.shape[1]} columns")

churned    = df[df['Churn'] == 1]
not_churned = df[df['Churn'] == 0]
churn_rate = df['Churn'].mean()
print(f"Overall churn rate: {churn_rate:.1%}\n")

# ── Helper ────────────────────────────────────────────────────────────────────
def churn_rate_by(col):
    """Return churn rate % grouped by a column, sorted descending."""
    return (
        df.groupby(col)['Churn']
        .mean()
        .mul(100)
        .sort_values(ascending=False)
        .round(1)
    )

# ── Chart 1: Churn by Contract Type ──────────────────────────────────────────
print("=" * 55)
print("FINDING 1 — Churn by contract type")
print("=" * 55)

contract_churn = churn_rate_by('Contract')
print(contract_churn.to_string())

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(contract_churn.index, contract_churn.values,
               color=['#E24B4A', '#EF9F27', '#1D9E75'])
ax.set_xlabel('Churn rate (%)')
ax.set_title('Churn rate by contract type', fontweight='bold', pad=12)
ax.axvline(churn_rate * 100, color='gray', linestyle='--',
           linewidth=1, label=f'Overall avg ({churn_rate:.1%})')
ax.legend(fontsize=9)
for bar, val in zip(bars, contract_churn.values):
    ax.text(val + 0.5, bar.get_y() + bar.get_height() / 2,
            f'{val}%', va='center', fontsize=10)
plt.tight_layout()
path1 = OUTPUT_PATH + 'chart1_contract_churn.png'
plt.savefig(path1)
plt.close()
print(f"Saved: {path1}\n")

# ── Chart 2: Churn by Tenure ──────────────────────────────────────────────────
print("=" * 55)
print("FINDING 2 — Churn by customer tenure")
print("=" * 55)

df['Tenure Group'] = pd.cut(
    df['Tenure in Months'],
    bins=[0, 12, 24, 48, 72],
    labels=['0–12 months', '13–24 months', '25–48 months', '49–72 months']
)
tenure_churn = churn_rate_by('Tenure Group')
print(tenure_churn.to_string())

fig, ax = plt.subplots(figsize=(7, 4))
colors = ['#E24B4A', '#EF9F27', '#378ADD', '#1D9E75']
bars = ax.bar(tenure_churn.index, tenure_churn.values, color=colors, width=0.5)
ax.set_ylabel('Churn rate (%)')
ax.set_title('Churn rate by customer tenure', fontweight='bold', pad=12)
ax.axhline(churn_rate * 100, color='gray', linestyle='--',
           linewidth=1, label=f'Overall avg ({churn_rate:.1%})')
ax.legend(fontsize=9)
for bar, val in zip(bars, tenure_churn.values):
    ax.text(bar.get_x() + bar.get_width() / 2, val + 0.5,
            f'{val}%', ha='center', fontsize=10)
plt.tight_layout()
path2 = OUTPUT_PATH + 'chart2_tenure_churn.png'
plt.savefig(path2)
plt.close()
print(f"Saved: {path2}\n")

# ── Chart 3: Top Churn Reasons ────────────────────────────────────────────────
print("=" * 55)
print("FINDING 3 — Why customers actually left")
print("=" * 55)

top_reasons = (
    churned['Churn Reason']
    .value_counts()
    .head(8)
)
print(top_reasons.to_string())

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(top_reasons.index[::-1], top_reasons.values[::-1],
               color='#378ADD')
ax.set_xlabel('Number of customers')
ax.set_title('Top 8 reasons customers churned', fontweight='bold', pad=12)
for bar, val in zip(bars, top_reasons.values[::-1]):
    ax.text(val + 5, bar.get_y() + bar.get_height() / 2,
            str(val), va='center', fontsize=9)
plt.tight_layout()
path3 = OUTPUT_PATH + 'chart3_churn_reasons.png'
plt.savefig(path3)
plt.close()
print(f"Saved: {path3}\n")

# ── Chart 4: Churn by Monthly Charge ─────────────────────────────────────────
print("=" * 55)
print("FINDING 4 — Churn by monthly charge")
print("=" * 55)

df['Charge Band'] = pd.cut(
    df['Monthly Charge'],
    bins=[0, 35, 65, 90, 120],
    labels=['$0–35', '$36–65', '$66–90', '$91–120']
)
charge_churn = churn_rate_by('Charge Band')
print(charge_churn.to_string())

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(charge_churn.index, charge_churn.values,
              color=['#1D9E75', '#378ADD', '#EF9F27', '#E24B4A'], width=0.5)
ax.set_ylabel('Churn rate (%)')
ax.set_title('Churn rate by monthly charge band', fontweight='bold', pad=12)
ax.axhline(churn_rate * 100, color='gray', linestyle='--',
           linewidth=1, label=f'Overall avg ({churn_rate:.1%})')
ax.legend(fontsize=9)
for bar, val in zip(bars, charge_churn.values):
    ax.text(bar.get_x() + bar.get_width() / 2, val + 0.5,
            f'{val}%', ha='center', fontsize=10)
plt.tight_layout()
path4 = OUTPUT_PATH + 'chart4_charge_churn.png'
plt.savefig(path4)
plt.close()
print(f"Saved: {path4}\n")

# ── Summary ───────────────────────────────────────────────────────────────────
print("=" * 55)
print("ANALYSIS SUMMARY")
print("=" * 55)
print(f"Total customers analysed : {len(df):,}")
print(f"Churned customers        : {df['Churn'].sum():,} ({churn_rate:.1%})")
print()
print("Top churn drivers found:")
print(f"  1. Contract type  — month-to-month churn rate: "
      f"{contract_churn.iloc[0]:.1f}% vs "
      f"{contract_churn.iloc[-1]:.1f}% on two-year plans")
print(f"  2. Tenure         — 0-12 month customers churn at "
      f"{tenure_churn.iloc[0]:.1f}%")
print(f"  3. Top churn reason: '{top_reasons.index[0]}' "
      f"({top_reasons.iloc[0]} customers)")
print(f"  4. Charge band    — highest churn in "
      f"{charge_churn.index[0]} band at {charge_churn.iloc[0]:.1f}%")
print()
print("Charts saved to /outputs:")
print(f"  {path1}")
print(f"  {path2}")
print(f"  {path3}")
print(f"  {path4}")
print()
print("Next step: run 03_stakeholder_summary.py to write up findings.")
