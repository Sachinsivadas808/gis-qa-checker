# GIS Data QA/QC Checker
A Python script that checks land parcel data for errors using pandas.

## Checks
- Missing values
- Duplicate parcel IDs
- Zero or negative areas

## How to run
```
pip install pandas
python qc_check.py
```

## Output
Errors are saved to 'qc_report.csv'.
With the sample data: 4 rows checked, 4 issues found.