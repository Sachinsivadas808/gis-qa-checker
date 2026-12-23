import pandas as pd
df =  pd.read_csv("parcels.csv")
missing = df[df .isna().any(axis=1)]

duplicates = df[df.duplicated(subset="parcel_id", keep=False)]

bad_area = df[df["area_sqm"] <= 0]
report = pd.concat([
    missing.assign(issue="missing value"),
    duplicates.assign(issue="duplicate parcel_id"),
    bad_area.assign(issue="invalid area"),
])
report.to_csv("qc_report.csv",index=False)
print(f"checked {len(df)} rows, found {len(report)} issues")
