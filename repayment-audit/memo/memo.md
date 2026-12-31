# Repayment audit: sample client

*30,000 card accounts, April to September 2005. Public data, so every number can be rerun from the notebook.*

## 1. Summary

- **The headline:** one missed payment nearly triples the chance of default next month, from 11.7% to 29.8%. Only about half of customers who miss for the first time get back on track by themselves.
- **The data warning:** the status code for a first missed payment changes in the last month, which makes late payment look like it jumped from 15% to 23%. Most of that jump is the code change.
- **First action:** start collections contact at the first missed payment, not the second.

## 2. Findings

1. **The data changes its definition in the last month.** The code for a first missed payment appears 3,688 times in September and almost never before. Read as is, late payers jump from 15% to 23% in a month, and most of that jump is the coding change. *Action: agree the status definitions before reporting any trend.*
2. **Late payment was already rising.** Under consistent coding, the share of customers late rose from 10.3% in April to 14.8% in August, up by over 40% in four months. *Action: check what changed in that window, such as pricing, credit limits or the economy.*
3. **The first miss is the moment to act.** Of 3,467 customers late for the first time in May, June or July, 47.9% were current again the next month, and about 4 in 10 defaulted in October. *Action: trigger a reminder and a call on the first missed payment.*

## 3. Repayment behaviour

![Default rate by months late](../figures/default_by_late_months.png)

| Months late out of six | Share of customers | Default next month |
|---|---|---|
| 0 | 66% | 11.7% |
| 1 | 15% | 29.8% |
| 3 | 4% | 50.9% |
| 6 | 4% | 70.3% |

Each month about 5% of current customers fall behind. Of customers two months late, 3 in 10 get back to current the next month. Once three or more months late, only 1 in 10 does. Recovery effort is worth far more early than late.

## 4. Next 90 days

| Action | Owner | Metric to watch |
|---|---|---|
| Contact every customer at the first missed payment | Collections | Share of first time late customers current again within 30 days |
| Fix status coding and document the definitions | Data team | One definition used in every report |
| Review what changed between April and August | Risk | Share of customers late, by month |

## 5. Method and limits

- **Data:** Default of Credit Card Clients by I-Cheng Yeh, UCI Machine Learning Repository, CC BY 4.0. 30,000 card holders in Taiwan, April to September 2005.
- **Definitions:** a status of 0 or below counts as current, 1 or above as late. Trends use April to August because of the September coding change.
- **Limits:** this is card data from 2005, not a pay as you go or lending book. In a real engagement I would run the same steps on the client's own repayment data and confirm their status definitions first.

*Joshua Aiyeetan. Retention and repayment audits for pay as you go solar, consumer fintech and consumer lending. [LinkedIn](https://www.linkedin.com/in/joshua-aiyeetan)*
