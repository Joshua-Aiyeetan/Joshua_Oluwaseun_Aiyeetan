# Credit and product depth audit: sample client

*Public data from a Czech retail bank, 1993 to 1998: 4,500 accounts, 1.06 million transactions, 892 cards and 682 loans. Every number can be rerun from the notebooks.*

## 1. Summary

- **Credit:** two rules built only from the customer's own account history would have removed two thirds of bad loans (72 down to 24) while turning away 12% of good ones. The bad rate falls from 13.7% to 5.7%.
- **Collections:** penalty interest for a negative balance shows up on 64 of 76 bad loans and only 6 of 606 good ones, usually within months of the loan starting. It is a ready made trigger for early contact.
- **Growth:** 2,618 customers without a loan already pass both rules, 3.8 times the current loan book. Only 1 in 5 accounts has a card, but once customers get one they use it for 30% of their withdrawals.
- **First actions:** add the two rules to loan decisions, start collections contact at the first penalty charge, and test a pre approved loan and card offer on the customers who pass.

## 2. Credit: who repays

A loan counts as bad if it finished unpaid or is running in debt. Rates use the 524 loans granted before 1998, because 1998 loans had little time to go bad.

1. **A negative balance before the loan predicts default.** 23 loans went to accounts that had already gone below zero. All 23 went bad, which is 32% of all bad loans. *Action: decline when the account has gone negative in its history, or send it to manual review.*
2. **Thin balance cover is the next signal.** For the rest, compare the average balance in the 3 months before the loan with the monthly payment. Below 6 payments, 31.6% of loans went bad. At 6 or more, 5.7% did.

![Bad rate by balance cover](../figures/bad_rate_by_balance_cover.png)

| Rule | Loans | Bad | Bad rate |
|---|---|---|---|
| Negative balance before loan | 23 | 23 | 100% |
| Balance under 6 monthly payments | 79 | 25 | 31.6% |
| Approve | 422 | 24 | 5.7% |

3. **Thin cover loans are big loans.** Their median amount is CZK 215,388 against CZK 98,082 for approved loans, with a median payment of CZK 7,179 against CZK 3,400. *Action: for thin cover applicants, offer a smaller loan whose payment fits 6 months of balance, instead of a flat decline, and track how those loans perform.*
4. **The rule holds on later loans.** Loans granted in 1993 to 1996 and in 1997 show the same pattern: every loan after a negative balance went bad, thin cover loans went bad 30% to 33% of the time, and approved loans 4.5% to 6.4%.
5. **Penalty interest flags trouble early.** For loans now running in debt, the first penalty charge came a median of 4.2 months after the loan started, and 23 of 37 within 6 months. *Action: contact the borrower at the first penalty charge.*

## 3. Growth: product depth

1. **There is a large pool of customers who look like good borrowers.** 3,818 accounts have no loan. 2,618 of them have never gone negative and hold an average balance worth at least 6 median loan payments (CZK 3,934). The current book is 682 loans. *Action: run a pre approved offer test on a sample of this pool before any wider rollout.*
2. **Card adoption is the gap, not card use.** The share of accounts with a card roughly doubled each year to 19.8% by the end of 1998. 807 of 892 card accounts used the card, and 83 of the 85 unused cards were issued in 1998. Card holders made 29.7% of their withdrawals by card, against 5.3% across the whole bank in 1998. *Action: offer cards to the 1,949 customers in the pool who do not have one.*
3. **Card holders repaid better, but that is not proof the card helps.** Card holders' loans went bad 3.8% of the time against 17.1% for others. The bank probably gave cards to customers it already trusted, so the card is left out of the rules.

![Card adoption](../figures/card_adoption.png)

## 4. Next 90 days

| Action | Owner | Metric to watch |
|---|---|---|
| Decline or review applications after a negative balance | Credit | Bad rate of new loans at 6 and 12 months |
| Size thin cover loans to 6 months of balance | Credit | Approval rate and bad rate of resized loans |
| Collections contact at the first penalty charge | Collections | Share of flagged loans back to current within 60 days |
| Pre approved loan and card test on a sample of the 2,618 | Growth | Take up rate and bad rate against a holdout group |

## 5. Method and limits

- **Data:** the PKDD 99 Discovery Challenge financial dataset from a Czech bank (often called the Berka dataset), 1993 to 1998. Amounts are in Czech koruna. The source states no licence, so the raw files are not in this repository.
- **Definitions:** bad means status B (finished, not paid) or D (running, in debt) at the end of 1998. Balance cover is the mean balance after each transaction in the 3 months before the loan, divided by the monthly payment. Penalty interest is the bank's own charge on a negative balance.
- **Checks:** the SQL version of the loan features matches the notebook exactly on all 682 loans.
- **No churn view:** almost every account stays active to the end of 1998, so the file looks like a sample of open accounts and cannot measure churn. On a client's own data, churn and activation come first.
- **Limits:** 524 mature loans is a small sample and the rules were read off the same data, so a client would test them on their own book. No age, gender or location data is used in any rule.

*Joshua Aiyeetan. Retention and repayment audits for pay as you go solar, consumer fintech and consumer lending. [LinkedIn](https://www.linkedin.com/in/joshua-aiyeetan)*
