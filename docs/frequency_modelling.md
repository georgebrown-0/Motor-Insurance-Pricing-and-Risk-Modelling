## Multivariable frequency modelling

The development partition was split by policy ID into 433,928 fitting policies
and 108,482 validation policies using an 80/20 split with `random_state=28`.
The original test partition was reserved for the final comparison.

The target was `PaidClaimNb`, the number of positive-payout claims during
each policy’s recorded exposure. The constant benchmark used one annual
rate for all policies. The driver-age-band benchmark estimated a separate
annual rate for each band. Both benchmarks divided total claims by total
exposure on the fitting subset and multiplied the assigned rate by each
validation policy’s exposure.

The multivariable Poisson GLM used a log link and a `log(Exposure)` offset.
It included driver-age bands with ages 18–20 as the reference, categorical
terms for `Area`, `VehPower`, `VehBrand`, `VehGas` and `Region`, and numeric
terms for `VehAge`, `BonusMalus` and `log(Density)`. Vehicle age entered as
a single numeric term because 36 individual vehicle ages had zero
positive-payout claims in the fitting subset. Separate coefficients for
those ages would push their fitted rates toward zero.

### Validation results

The validation subset recorded 4,243 positive-payout claims. Mean Poisson
deviance was calculated from observed and predicted claim counts per
policy. The predicted-to-observed ratio compares total claim counts across
the validation portfolio.

| Model | Mean Poisson deviance | Predicted / observed claims |
|---|---:|---:|
| Constant benchmark | 0.252182 | 0.9968 |
| Driver-age-band benchmark | 0.249791 | 0.9973 |
| Multivariable Poisson GLM | 0.239649 | 0.9968 |

The multivariable GLM reduced mean Poisson deviance by 4.97% relative to
the constant benchmark and 4.06% relative to the driver-age-band benchmark.
All three models underpredicted the portfolio total by less than 0.4%.
The GLM therefore improved policy-level predictions while aggregate
calibration remained similar.