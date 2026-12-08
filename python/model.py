%run ../python/data_pipeline.py
from python.policy_partition import data_partition
train_frequency, _, train_severity, _ = data_partition(
    frequency, severity
)
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
from patsy import build_design_matrices, dmatrix

ids = train_frequency.index.to_series()
fit_ids = ids.sample(frac=0.8, random_state=28).to_numpy()
validate_ids = ids[~ids.isin(fit_ids)].to_numpy()

fit_frequency = train_frequency[train_frequency.index.isin(fit_ids)]
validate_frequency = train_frequency[train_frequency.index.isin(validate_ids)]

claim_count = fit_frequency["PaidClaimNb"]
exposure = fit_frequency["Exposure"]
intercept = pd.DataFrame({"const": 1.0}, index=claim_count.index)

driv_age_edges = [17, 18, 19, 20, *range(21, 81, 5), 79, 100]
driv_age_band = pd.cut(fit_frequency["DrivAge"], bins=driv_age_edges, right=True)
driv_age_indicators = pd.get_dummies(driv_age_band, dtype=float)
driv_age_reference = pd.Interval(41, 46, closed="right")

driv_age_indicators = driv_age_indicators.drop(columns=driv_age_reference)
driv_age_indicators.columns = [f"driv_age_{band}" for band in driv_age_indicators.columns]

area_indicators = pd.get_dummies(fit_frequency["Area"], dtype=float, drop_first=True, prefix="area_")
vehpower_indicators = pd.get_dummies(fit_frequency["VehPower"].clip(upper=12), dtype=float, drop_first=True, prefix="vehpower_")
vehbrand_indicators = pd.get_dummies(fit_frequency["VehBrand"], dtype=float, drop_first=True, prefix="vehbrand_")
vehgas_indicators = pd.get_dummies(fit_frequency["VehGas"], dtype=float, drop_first=True, prefix="vehgas_")
region_indicators = pd.get_dummies(fit_frequency["Region"], dtype=float, drop_first=True, prefix="region_")

vehage_raw = fit_frequency["VehAge"]
vehage = vehage_raw.clip(upper=20) / 20

vehage_spline = pd.DataFrame({
    "vehage_linear": vehage,
    "vehage_squared": vehage**2,
    "vehage_cubed": vehage**3,
    "vehage_cubic_above_3": (vehage - 3 / 20).clip(lower=0)**3,
    "vehage_cubic_above_10": (vehage - 10 / 20).clip(lower=0)**3,
})

vehage_at_0 = vehage_raw.eq(0).astype(float).rename("vehage_at_0")
vehage_at_1 = vehage_raw.eq(1).astype(float).rename("vehage_at_1")

log_density = np.log(fit_frequency["Density"]).rename("log_density")
bonusmalus = fit_frequency["BonusMalus"]
bonusmalus_capped = bonusmalus.clip(upper=150).rename("bonusmalus_capped")
bm = (bonusmalus_capped - 50) / 100

bonusmalus_spline = pd.DataFrame({
    "bonusmalus_linear": bm,
    "bonusmalus_squared": bm**2,
    "bonusmalus_cubed": bm**3,
    "bonusmalus_cubic_above_60": (bm - 0.10).clip(lower=0)**3,
    "bonusmalus_cubic_above_100": (bm - 0.50).clip(lower=0)**3,
})
bonusmalus_at_100 = bonusmalus.eq(100).astype(float).rename("bonusmalus_at_100")
exog = pd.concat([
    intercept,
    driv_age_indicators,
    area_indicators,
    vehpower_indicators,
    vehage_spline,
    vehage_at_0,
    vehage_at_1,
    vehbrand_indicators,
    vehgas_indicators,
    region_indicators,
    log_density,
    bonusmalus_spline,
    bonusmalus_at_100
], axis=1)

model = sm.GLM(
    endog=claim_count,
    exog=exog,
    family=sm.families.Poisson(link=sm.families.links.Log()),
    offset=np.log(exposure),
)
full_result = model.fit()