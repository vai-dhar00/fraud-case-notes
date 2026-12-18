# Data dictionary: Sparkov synthetic credit-card transactions

**Source:** Kaggle `kartik2112/fraud-detection`, downloaded with `scripts/download_data.sh`.
**Synthetic data:** generated with the Sparkov tool. No real people or cards. Results will not match real-world performance.

**Split (provided, time-based):**
- Train: 1,296,675 rows, 
    2019-01-01 to 2020-06-21 12:13:37
    fraud rate 0.579%
- Test: 555,719 rows, 
    2020-06-21 12:14:25 to 2020-12-31
    fraud rate 0.386%
- The test set is not explored. It is used only for final evaluation.

## Roles
- **ID**: identifier, used for grouping or lookups, never arithmetic
- **SENSITIVE**: personal data, never sent to the agent or shown in a case note
- **FEATURE SOURCE**: may be used, directly or after a calculation, as model input
- **LABEL**: what the model predicts

## Columns
| Column | Role | Notes |
|--------|------|-------|
| trans_date_trans_time | FEATURE SOURCE | Transaction time. Source of hour-of-day and rolling-window features. |
| cc_num | ID, SENSITIVE | Card number. 983 distinct cards. Show last 4 digits at most. |
| merchant | ID, FEATURE SOURCE | 693 merchants. Every name has a `fraud_` prefix from the generator; stripped in cleaning. |
| category | FEATURE SOURCE | 14 categories. |
| amt | FEATURE SOURCE | USD. Right-skewed: mean $70.35, median $47.52, max $28,948.90. |
| first, last | SENSITIVE | Cardholder name. |
| gender | SENSITIVE | Not used as a feature (fairness). |
| street, city, state, zip | SENSITIVE | Cardholder address. zip stored as integer (leading zeros lost). |
| lat, long | SENSITIVE, FEATURE SOURCE | Cardholder home. Used only to compute distance to merchant. |
| city_pop | FEATURE SOURCE | Population of cardholder's city. |
| job | SENSITIVE | Not used as a feature (can proxy for income). |
| dob | SENSITIVE | Date of birth, stored as text. Age not used as a feature (fairness). |
| trans_num | ID | Unique per row (primary key). |
| unix_time | FEATURE SOURCE (duplicate) | Same event as trans_date_trans_time, as seconds since 1970. Only one time column is kept. |
| merch_lat, merch_long | FEATURE SOURCE | Merchant location. Used to compute distance from home. |
| is_fraud | LABEL | 1 = fraud, 0 = legitimate. |

## Decisions
1. **No gender, age or job in the model**, even if they would raise the score. Recorded for the model card.
2. **The agent never receives SENSITIVE columns.** It can't leak what it never sees.
3. **The `fraud_` merchant prefix is removed** before modelling, so it can't mislead the model or the agent.