# Exploratory Data Analysis

## Exposure and positive-payout frequency

### Exposure

The development partition contains 542,410 policies, 286,707.86 policy-years of exposure and 21,141 recorded positive payouts. The observed frequency is the sum of `PaidClaimNb` divided by the sum of `Exposure`, including exposure from policies with zero recorded payouts. This gives a baseline of **7.374 positive payouts per 100 policy-years**.

Median exposure is 0.49 years, with the middle 50% of policies between 0.18 and 0.99 years. The histogram shows a concentration near one year. Recorded exposure ranges from approximately 0.00273 to 2.01 years.

<img src="figures/exposure_histogram.png" alt="Histogram of policy exposure in years" width="600">

| Exposure group | Policies | Policy-years | Positive payouts | Positive payouts per 100 policy-years |
|---|---:|---:|---:|---:|
| At most one year | 541,438 | 285,624.46 | 21,098 | 7.387 |
| Above one year | 972 | 1,083.40 | 43 | 3.969 |
| All development policies | 542,410 | 286,707.86 | 21,141 | 7.374 |

Policies with exposure above one year account for 0.18% of development policies and 0.38% of development exposure. Their observed payout rate is lower, based on 43 payouts.

Excluding exposures above one year increases the baseline from 7.374 to 7.387 positive payouts per 100 policy-years, a relative increase of approximately 0.18%. This sensitivity check measures the impact on the portfolio baseline. I will retain exposures above one year as recorded and use 7.374 positive payouts per 100 policy-years as the constant annual frequency benchmark.

### Positive claim severity

The development partition contains 21,141 matched positive claim records, reconciling to the development total of `PaidClaimNb`. The claims sum to €48,320,434.98, giving a **mean severity of €2,285.63 per positive claim**. The median is €1,172.00, and recorded amounts range from €1.00 to €4,075,400.56. The mean exceeds the median because large claims pull up the average.

The histogram shows claim amounts below €5,000, which account for **95.29%** of development claims. Within this range, amounts are concentrated around €1,000–1,300. The €5,000 cutoff applies to the figure only.

<img src="figures/payout_log_histogram.png" alt="Histogram of positive claim amounts below 5,000 on a linear scale" width="600">

Claims at or above the 99th percentile account for **38.44% of total recorded claim cost**. Excluding those claims for a sensitivity check reduces mean severity from €2,285.63 to €1,421.37, a decrease of **37.81%**. This shows that a small fraction of claims has a substantial influence on the estimated cost per claim.

Retain the full set of positive claims for the severity benchmark. Use the full development mean of €2,285.63 per positive claim as the constant benchmark. A Gamma GLM is a reasonable candidate for positive, right-skewed amounts.