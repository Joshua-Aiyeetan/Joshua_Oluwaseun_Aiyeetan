# Data

Raw files are not committed. Put them in `data/raw/`.

The data is the financial dataset from the PKDD 99 Discovery Challenge, prepared by Petr Berka from a Czech bank and often called the Berka dataset. It is widely mirrored, for example on Kaggle under "Berka dataset". The source states no licence, so the files are not redistributed here.

| File | Rows | What it is |
|---|---|---|
| `account.csv` | 4,500 | One row per account, with opening date and statement frequency |
| `client.csv` | 5,369 | Clients. Not used in any rule |
| `disp.csv` | 5,369 | Links clients to accounts, as owner or user |
| `card.csv` | 892 | Cards, linked through `disp` |
| `loan.csv` | 682 | One loan per account at most, with amount, term, monthly payment and status |
| `order.csv` | 6,471 | Standing orders |
| `trans.csv` | 1,056,320 | Every transaction, with the balance after it |
| `district.csv` | 77 | District statistics. Not used |

All files are semicolon separated. Dates are written as YYMMDD. Codes are in Czech, and `src/bank.py` translates them:

| Field | Code | Meaning |
|---|---|---|
| trans `type` | PRIJEM, VYDAJ, VYBER | credit, debit, cash withdrawal |
| trans `operation` | VKLAD, PREVOD Z UCTU, VYBER, VYBER KARTOU, PREVOD NA UCET | cash deposit, transfer in, cash withdrawal, card withdrawal, transfer out |
| trans `k_symbol` | UROK, SLUZBY, SANKC. UROK | interest credited, statement fee, penalty interest on a negative balance |
| trans `k_symbol` | SIPO, DUCHOD, POJISTNE, UVER | household payment, pension, insurance, loan payment |
| loan `status` | A, B, C, D | finished and paid, finished and not paid, running and up to date, running and in debt |
