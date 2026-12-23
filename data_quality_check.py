
import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent
REPORT_PATH = BASE_PATH / "reports"

REPORT_PATH.mkdir(exist_ok=True)

csv_files = sorted(BASE_PATH.glob("*.csv"))

dataset_summary = []
missing_value_report = []
duplicate_report = []

print("=" * 60)
print("OLIST DATA QUALITY ANALYSIS")
print("=" * 60)

for file in csv_files:
    print(f"\nAnalyzing: {file.name}")

    df = pd.read_csv(file)

    total_rows = len(df)
    total_columns = len(df.columns)
    total_missing = int(df.isnull().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    dataset_summary.append({
        "file_name": file.name,
        "total_rows": total_rows,
        "total_columns": total_columns,
        "total_missing_values": total_missing,
        "duplicate_rows": duplicate_rows
    })

    for column in df.columns:
        missing_count = int(df[column].isnull().sum())

        missing_value_report.append({
            "file_name": file.name,
            "column_name": column,
            "missing_count": missing_count,
            "missing_percentage": round(
                (missing_count / total_rows) * 100, 2
            )
        })

    duplicate_report.append({
        "file_name": file.name,
        "duplicate_rows": duplicate_rows
    })

summary_df = pd.DataFrame(dataset_summary)
missing_df = pd.DataFrame(missing_value_report)
duplicates_df = pd.DataFrame(duplicate_report)

summary_df.to_csv(REPORT_PATH / "dataset_summary.csv", index=False)
missing_df.to_csv(REPORT_PATH / "missing_values.csv", index=False)
duplicates_df.to_csv(REPORT_PATH / "duplicate_rows.csv", index=False)

print("\n" + "=" * 60)
print("DATA QUALITY SUMMARY")
print("=" * 60)

print(summary_df.to_string(index=False))

print("\nReports saved successfully in the reports folder.")
