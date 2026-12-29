> **DRAFT for Joshua to review and rewrite in his own words. Not for clients yet.**
> The repayment half uses real results from `notebooks/02_repayment_roll_rates.ipynb`. The retention half is waiting on the Online Retail II data, so its numbers are placeholders marked TODO.

# Retention and repayment audit: sample client

## 1. Summary

- **The headline:** a single missed payment nearly triples the chance of default next month, from 11.7% to 29.8%, and only about half of first time late payers get back on track by themselves.
- **What it is worth:** TODO, once the retention half is done. Frame it as defaults avoided if half of the non curing first time late payers are brought back to current, using the client's own balance per customer.
- **First action:** start collections contact at the first missed payment, not the second.

## 2. Retention curve

TODO: cohort heatmap from `notebooks/01_cohort_retention.ipynb`, months 0 to 12, and two sentences on where most customers drop and whether newer cohorts do better.

## 3. Findings

1. **The data changes its definition in the last month.** The code for a first missed payment appears 3,688 times in September and almost never before. Read as is, late payers jump from 15% to 23% in a month. Most of that jump is the coding change. *Action: agree the status definitions with the client before reporting any trend.*
2. **Late payment was already rising.** Under consistent coding, the share of customers late rose from 10.3% in April to 14.8% in August, up by over 40% in four months. *Action: check what changed in that window, for example pricing, limits or the economy.*
3. **The first miss is the moment to act.** Of 3,467 customers late for the first time in May, June or July, 47.9% were current again the next month, and about 4 in 10 defaulted in October. *Action: trigger a reminder and a call on the first missed payment.*

## 4. Repayment behaviour

![Default rate by months late](../figures/default_by_late_months.png)

| Months late out of six | Share of customers | Default next month |
|---|---|---|
| 0 | 66% | 11.7% |
| 1 | 15% | 29.8% |
| 3 | 4% | 50.9% |
| 6 | 4% | 70.3% |

Each month about 5% of current customers fall behind. Of customers two months late, 3 in 10 get back to current the next month. Once three or more months late, only 1 in 10 does. Recovery effort is worth far more early than late.

## 5. Next 90 days

| Action | Owner | Metric to watch | Expected effect |
|---|---|---|---|
| Contact every customer at first missed payment | Collections | Cure rate within 30 days of first miss | TODO, state as an estimate |
| Fix status coding and document definitions | Data team | One definition used in all reports | Trends that can be trusted |
| Review what changed between April and August | Risk | Late share by month | Cause of the rise found |
| TODO: retention action from section 2 | Growth | TODO | TODO |

## 6. Method and limits

- **Data:** Default of Credit Card Clients, UCI Machine Learning Repository, CC BY 4.0. 30,000 card holders in Taiwan, April to September 2005. TODO: add the citation from the UCI page, and the same for Online Retail II.
- **Definitions:** status 0 or below counts as current, 1 or above as late. Trends use April to August because of the September coding change.
- **Limits:** this is card data from 2005, not a pay as you go or lending book. In a real engagement I would rerun the same steps on the client's repayment data and confirm their status definitions first.

*Joshua Aiyeetan. Fixed price Retention and Cohort Audits for pay as you go solar, asset finance and consumer lending. [LinkedIn](https://www.linkedin.com/in/joshua-aiyeetan)*
