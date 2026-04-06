---
name: stakeholder-summary
description: Use this skill whenever the user wants to communicate analysis findings to a non-technical audience. Triggers include: "write a summary", "explain these results", "write an executive summary", "turn this into a report", "how do I present this finding", "write this up for my manager", or any request to translate data or model outputs into plain English. Also use when the user has finished an analysis and asks "what now" or "how do I share this". Always use this skill when findings need to go beyond the data team.
---

# Stakeholder summary skill

Turns analysis outputs into clear, confident, one-page summaries for non-technical readers.

## The structure — always follow this order

1. **One-sentence headline** — the most important finding, stated as a conclusion not a question
2. **Business impact** — what this means in dollars, customers, or decisions (1-2 sentences)
3. **Three key findings** — bullet points, each leading with the insight not the stat
4. **What we recommend** — one clear next step or decision the reader can act on
5. **How we did this** — one short paragraph, plain English, no jargon

## Template

Fill in the brackets based on your actual analysis results:

---

**[HEADLINE: State the main conclusion as a fact]**

Example: "Customers on month-to-month contracts are three times more likely to churn than those on annual plans."

**What this means for the business**
[1-2 sentences on revenue impact, customer count, or strategic implication]
Example: "With a 26% churn rate, the company is losing approximately 1,800 customers per quarter — representing $X in annual recurring revenue."

**Key findings**
- [Insight 1]: [Stat that supports it]. Example: "Contract type is the strongest predictor of churn — month-to-month customers churn at 43% vs 11% on two-year plans."
- [Insight 2]: [Stat that supports it]. Example: "Customers in their first 12 months are the highest risk — 50% of churned customers left within their first year."
- [Insight 3]: [Stat that supports it]. Example: "Customers without tech support or online security add-ons are twice as likely to churn."

**Recommended action**
[One clear, specific action the reader can take]
Example: "Prioritize retention outreach for month-to-month customers in their first 6 months — this group represents the highest churn risk and the largest opportunity."

**How we analyzed this**
[2-3 sentences, no jargon. Mention the dataset size, the approach, and any important caveats]
Example: "We analyzed 7,043 customer records from the past 12 months. We examined 20 variables including contract type, tenure, services, and billing to identify which factors most strongly predicted churn. Results reflect historical patterns and should be validated against current customer segments before making large-scale decisions."

---

## Writing rules

- Lead every bullet with the insight, not the method. Write "Long-tenure customers churn less" not "We found that when we looked at tenure..."
- Use plain numbers. Write "1 in 4 customers" not "a churn rate of 26.5%"
- Avoid all of these words: leverage, utilize, methodology, granular, actionable insights, deep dive, robust
- One recommendation only. More than one = decision paralysis for the reader
- Keep the whole summary to one page (400 words maximum)
- Always include one caveat — it builds trust and shows analytical honesty

## Quick prompts to generate a summary

When ready to write, give Claude:
1. Your top 3 findings with the supporting numbers
2. The dataset size
3. Who the audience is (manager, executive, client)

Example: "Summarize these findings for my manager: [paste findings]. Dataset: 7,043 customers. Top churn drivers: contract type, tenure under 12 months, no tech support add-on."
