# Exploratory Data Analysis

## Exposure and positive-payout frequency

### Exposure

The development partition contains 542,410 policies, 286,707.86 policy-years of exposure and 21,141 recorded positive payouts. The observed frequency is the sum of `PaidClaimNb` divided by the sum of `Exposure`, including exposure from policies with zero recorded payouts. This gives a baseline of **7.374 positive payouts per 100 policy-years**.

Median exposure is 0.49 years, with the middle 50% of policies between 0.18 and 0.99 years. The histogram shows a concentration near one year. Recorded exposure ranges from approximately 0.00273 to 2.01 years.

<img src="figures/exposure_histogram.png" alt="Histogram of policy exposure in years" width="500">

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

<img src="figures/payout_log_histogram.png" alt="Histogram of claim amounts below 5,000" width="500">

Claims at or above the 99th percentile account for **38.44% of total recorded claim cost**. Excluding those claims for a sensitivity check reduces mean severity from €2,285.63 to €1,421.37, a decrease of 37.81%. This shows that a small fraction of claims has a substantial influence on the estimated cost per claim.

Retain the full set of positive claims for the severity benchmark. Use the full development mean of €2,285.63 per positive claim as the constant benchmark. A Gamma GLM is a reasonable candidate for positive, right-skewed amounts.

## Risk Characteristics

The comparisons use the development partition. Frequency is the number of positive payouts divided by total policy-years, including exposure from policies with no recorded payout. Severity is the mean recorded amount per positive claim. These comparisons are unadjusted for other policy characteristics.

### Driver age

<img src="figures/drivage_group_frequency.png" alt="Positive-payout frequency by driver age band" width="500">

Positive-payout frequency falls sharply across the youngest age bands, from 24.49 per 100 policy-years at ages 18–20 to 13.10 at ages 21–25 and 8.29 at ages 26–30. The rates vary within a narrower range after age 30. This pattern motivates testing a nonlinear driver-age effect in the frequency model.

<img src="figures/drivage_group_severity.png" alt="Mean positive claim severity by driver age band" width="500">

Mean severity for drivers aged 18–20 was €13,058 per positive claim, compared with €2,239 for drivers aged 21–25. In the youngest band, the largest 1% of claims accounted for 86% of total recorded claim cost. The two largest claims were €4,075,400.56 and €1,403,057.40, while the third largest was €56,219.60.

This concentration shows why the youngest band’s mean is sensitive to a handful of extreme claims.

### Area

<img src="figures/area_group_frequency.png" alt="Positive-payout frequency by area" width="500">

Positive-payout frequency rises from 5.43 per 100 policy-years in Area A to 9.51 in Area E, then dips slightly to 9.36 in Area F. This pattern supports testing `Area` as a categorical frequency predictor and checking whether the differences persist after accounting for other characteristics.

<img src="figures/area_group_severity.png" alt="Mean positive claim severity by area" width="500">

Mean severity ranges from about €2,074 to €2,236 per positive claim in Areas A, C, D and E. Area B is higher at €3,638, while Area F is lower at €1,520. The top 1% of claims in area B account for around 62% of its total severity.

## Benchmark predictions

The benchmarks were fitted on the development partition and scored on the test partition. Frequency errors compare predicted and observed positive-payout counts per policy over its recorded exposure. Severity errors compare predicted and observed amounts per positive claim.

### Constant benchmarks

The frequency benchmark uses total development payouts divided by total development exposure. Each policy's predicted count is this annual rate multiplied by its exposure. The severity benchmark predicts the development mean claim amount for every positive claim.

| Outcome | Fitted benchmark | Test MAE | Test MSE |
|---|---:|---:|---:|
| Positive-payout frequency | 7.374 payouts per 100 policy-years | 0.074356 payouts | 0.042527 payouts² |
| Positive claim severity | €2,285.63 per positive claim | €2,225.84 | 391,767,622.21 €² |

The two constant benchmarks give a combined expected recorded claim cost of €168.54 per policy-year. This agrees with dividing the total development claim cost by total development exposure.

### Age-band frequency benchmark

A separate annual payout rate was estimated for each driver age band using development policies. Each test policy was assigned the rate for its age band, then that rate was multiplied by its exposure.

| Outcome | Test MAE | Test MSE |
|---|---:|---:|
| Positive-payout frequency by driver age band | 0.074224 payouts | 0.042480 payouts² |

The age-band benchmark gave slightly lower MAE and MSE than the constant frequency benchmark on the same test policies. The improvement was small.