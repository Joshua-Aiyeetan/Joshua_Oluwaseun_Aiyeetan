# Data

Raw files are not committed. Download them into `data/raw/`.

| File | Source | Licence | What it is |
|---|---|---|---|
| `online_retail_II_2009_2010.csv`, `online_retail_II_2010_2011.csv` | [UCI Machine Learning Repository, dataset 502](https://archive.ics.uci.edu/dataset/502/online+retail+ii) | CC BY 4.0 | About 1.07 million order lines from a UK online retailer, December 2009 to December 2011. The download is one Excel file with a sheet per year; save each sheet as CSV. |
| `default_of_credit_card_clients.xls` | [UCI Machine Learning Repository, dataset 350](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) | CC BY 4.0 | 30,000 card holders in Taiwan with six months of repayment status, bills and payments, April to September 2005 |

Online Retail II is by Daqing Chen and Default of Credit Card Clients is by I-Cheng Yeh, both published on the UCI Machine Learning Repository. Both licences allow reuse with credit.

Neither is pay as you go or lending book data. The retail file gives real acquisition cohorts over two years, which a retention curve needs. The card file gives month by month repayment status, which roll rates and cure rates need.
