# Retention and repayment audit: sample client

*Two public datasets: two years of orders from a UK online retailer, and six months of repayments on 30,000 card accounts. Every number can be rerun from the notebooks.*

## 1. Summary

- **Retention:** 58% of new customers never buy again within three months, and the first order predicts who stays. Revenue per new customer more than triples over the first year, because the customers who stay spend more.
- **Repayment:** one missed payment nearly triples the chance of default next month, from 11.7% to 29.8%, and only about half of first time late payers recover by themselves.
- **Data warning:** the status code for a first missed payment changes in the last month of the card data, which makes late payment look like it jumped from 15% to 23%.
- **First actions:** win the second purchase within 30 days, and start collections contact at the first missed payment.

## 2. Retention

These orders come from a UK online retailer. The same cohort method applies to repeat repayments and top ups at pay as you go solar and consumer lending companies.

![Cohort retention heatmap](../figures/retention_heatmap.png)

1. **Most customers are lost right after the first purchase.** 58% of new customers did not buy again within three months. After that the curve is almost flat: about 21% of a cohort buys in month 1, 21% in month 3 and 18% in month 12. *Action: put the retention effort into the first 30 days.*
2. **The first order predicts who stays.** Customers in the top quarter by first month spend (median £732) came back within three months 53% of the time, against 29% for the bottom quarter (median £115). *Action: give small first orders a reason to come back, such as a second order offer.*
3. **A new customer's value builds over the year.** Revenue per new customer adds up from £442 in the first month to £717 by month 3 and £1,497 by month 12. Revenue retention at month 12 is 25.0%, above customer retention of 18.4%, so the customers who stay spend more.
4. **Autumn customers are seasonal, not lost.** Cohorts from September to November 2010 had only 10% to 13% buying in month 3, but 19% to 26% bought again in month 12, the next autumn. *Action: judge these cohorts on a 12 month view and plan a reactivation before the next season.*
5. **New customer numbers fell sharply.** New customers dropped from 3,387 in 2010 to 1,508 in January to November 2011. *Action: review acquisition alongside retention, because retention alone cannot make up that gap.*

## 3. Repayment

1. **The data changes its definition in the last month.** The code for a first missed payment appears 3,688 times in September and almost never before. Read as is, late payers jump from 15% to 23% in a month, and most of that jump is the coding change. *Action: agree the status definitions before reporting any trend.*
2. **Late payment was already rising.** Under consistent coding, the share of customers late rose from 10.3% in April to 14.8% in August, up by over 40% in four months.
3. **The first miss is the moment to act.** Of 3,467 customers late for the first time in May, June or July, 47.9% were current again the next month, and about 4 in 10 defaulted in October. *Action: trigger a reminder and a call on the first missed payment.*

| Months late out of six | Share of customers | Default next month |
|---|---|---|
| 0 | 66% | 11.7% |
| 1 | 15% | 29.8% |
| 3 | 4% | 50.9% |
| 6 | 4% | 70.3% |

Each month about 5% of current customers fall behind. Of customers two months late, 3 in 10 get back to current the next month. Once three or more months late, only 1 in 10 does.

## 4. Next 90 days

| Action | Owner | Metric to watch |
|---|---|---|
| Second purchase offer within 30 days, aimed at small first orders | Growth | Share of new customers buying again within 3 months |
| Reactivation campaign for last autumn's customers before the season | Growth | Month 12 return rate of autumn cohorts |
| Contact every customer at the first missed payment | Collections | Share of first time late customers current again within 30 days |
| Fix status coding and document the definitions | Data team | One definition used in every report |

## 5. Method and limits

- **Retention data:** Online Retail II by Daqing Chen, UCI Machine Learning Repository, CC BY 4.0. 1,044,848 order lines from December 2009 to December 2011. Removed from the purchase lines: 235,287 lines with no customer ID, 18,446 cancellations, 70 lines with zero or negative quantity or price and 11,620 exact duplicates, leaving 779,425 lines. December 2011 is a partial month and is left out, which leaves 5,850 customers. Cancellations never count as a purchase, but their value is subtracted in the month they happen, so revenue is net: £843,363 from 17,645 cancellation lines. The December 2009 cohort also holds existing customers, so it is left out of the averages. Values are in pounds sterling.
- **Repayment data:** Default of Credit Card Clients by I-Cheng Yeh, UCI Machine Learning Repository, CC BY 4.0. 30,000 card holders in Taiwan, April to September 2005. A status of 0 or below counts as current, 1 or above as late, and trends use April to August because of the September coding change.
- **Checks:** the SQL version of the cohort table matches the notebook exactly.
- **Limits:** neither dataset is a pay as you go or lending book. In a real engagement I would run the same steps on the client's own data and confirm their definitions first.

*Joshua Aiyeetan. Retention and repayment audits for pay as you go solar, consumer fintech and consumer lending. [LinkedIn](https://www.linkedin.com/in/joshua-aiyeetan)*
