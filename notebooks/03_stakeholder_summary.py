# 03_stakeholder_summary.py
# Customer Churn Analysis — Step 3: Stakeholder Summary
# Uses the stakeholder-summary skill structure

OUTPUT_PATH = 'outputs/stakeholder_summary.txt'

summary = """
================================================================
CUSTOMER CHURN ANALYSIS — EXECUTIVE SUMMARY
================================================================

Nearly 1 in 4 customers are leaving — and most are going to competitors.

BUSINESS IMPACT
---------------
With a 26.5% churn rate, 1,869 out of 7,043 customers have left.
Customers on month-to-month contracts — the majority of the base —
are churning at nearly 18x the rate of customers on two-year plans
(45.8% vs 2.5%), representing the single largest retention risk.

KEY FINDINGS
------------
1. Contract type is the strongest predictor of churn.
   Month-to-month customers churn at 45.8%, compared to 10.7% on
   one-year plans and just 2.5% on two-year plans. Locking customers
   into longer contracts is the most direct lever available.

2. The first 12 months are the highest-risk period.
   Customers in their first year churn at 47.4% — nearly double the
   overall average. Churn drops sharply after 24 months (20.4%) and
   again after 48 months (9.5%). Early engagement and onboarding
   quality are critical to long-term retention.

3. Competitors are the #1 reason customers leave.
   624 of 1,869 churned customers cited competitor offerings as the
   reason — better devices (313), better offers (311), more data (117),
   or faster speeds (100). Price ("too high") was cited by only 78
   customers, suggesting this is a product and perception problem,
   not primarily a pricing problem.

4. Mid-range billing customers churn at the highest rate.
   Customers paying $66–90/month churn at 36.3% — higher even than
   the $91–120 band (32.8%). This suggests customers in the mid-tier
   may feel they are not getting enough value for their spend.

RECOMMENDED ACTION
------------------
Prioritise retention outreach for month-to-month customers in their
first 12 months. This group combines the highest churn risk (45.8%
on contract type × 47.4% on tenure) with the largest opportunity for
intervention — before the customer has decided to leave.

A targeted offer to move new month-to-month customers to a one-year
plan within their first 90 days could materially reduce overall churn.

HOW WE ANALYSED THIS
---------------------
We analysed 7,043 customer records including contract type, tenure,
billing, services, and self-reported churn reasons. Churn rates were
calculated per segment and compared against the overall average of
26.5%. Results reflect historical patterns in this dataset and should
be validated against current customer data before large-scale action.

================================================================
"""

print(summary)

with open(OUTPUT_PATH, 'w') as f:
    f.write(summary)

print(f"Summary saved to: {OUTPUT_PATH}")
print("\nProject complete. Files in /outputs:")
print("  chart1_contract_churn.png")
print("  chart2_tenure_churn.png")
print("  chart3_churn_reasons.png")
print("  chart4_charge_churn.png")
print("  stakeholder_summary.txt")
print("\nYour project is portfolio-ready.")
