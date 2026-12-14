# Pandas Practice

Structured Jupyter notebooks covering core Pandas workflows, from basic data structures and inspection to data cleaning, statistical summaries, and exploratory profiling.

## Notebooks Overview

- **`01_series_and_dataframe_basics.ipynb`** — Creating Series and DataFrames, indexing, and basic inspection.
- **`02_read_and_inspect.ipynb`** — Loading tabular data and inspecting structure, shapes, and column types.
- **`03_cleaning_missing_values.ipynb`** — Handling missing entries with `dropna()` and `fillna()` (constant values, mean, median, and mode).
- **`04_cleaning_duplicates_and_wrong_data.ipynb`** — Detecting/removing duplicate rows and fixing invalid or out-of-range values.
- **`05_cleaning_wrong_format.ipynb`** — Converting column data types and fixing formatting inconsistencies.
- **`06_eda_and_profiling.ipynb`** — Generating a sample workout dataset (`workout_vitals.csv`), cleaning records, computing `describe()` and `corr()`, and optionally exporting HTML profile reports with `ydata-profiling` (`data_profiling`).

## Notes

- Standalone notebooks can be run sequentially or individually using a Python environment with `pandas` and `numpy` installed.
- Generated HTML reports and temporary sample files are ignored via the root `.gitignore`.