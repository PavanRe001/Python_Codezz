# Data Science

> A collection of Jupyter notebook analyses — NumPy, Pandas, Matplotlib, Seaborn, and Plotly — each in its own subfolder with its dataset and notes.

Most subfolders follow the same layout: a completed notebook (`*(complete).ipynb`), the CSV data it uses, and a `Readme.md` summarising the learning points. `Pandas - projects/` is a plain Python script instead of a notebook.

## Analyses

| # | Folder | Topic | Data | Main tools |
|---|--------|-------|------|------------|
| 1 | `Computation with NumPy/` | N-dimensional arrays: creation, slicing, broadcasting, and manipulating an image as an array | `yummy_macarons.jpg` | NumPy, Matplotlib |
| 2 | `Data Exploration using Pandas/` | Exploring college-major salaries: cleaning, sorting, `idxmax`/`idxmin`, groupby | `salaries_by_college_major.csv` | Pandas |
| 3 | `Dr Semmelweis Analysis/` | Handwashing and childbed-fever deaths: histograms, KDEs, and significance testing | `annual_deaths_by_clinic.csv`, `monthly_deaths.csv` | Pandas, NumPy, Matplotlib, SciPy |
| 4 | `Google Play Store Analysis/` | Cleaning and visualising Android app data: ratings, installs, pricing, categories | `apps.csv` | Pandas, Plotly |
| 5 | `Google Trends Data Viz/` | Search-trend time series vs. Bitcoin/Tesla prices and unemployment rates; resampling and date-axis styling | 5 CSVs in `data files/` | Pandas, Matplotlib |
| 6 | `Nobel Prize Analysis/` | Laureate demographics, geography (choropleth), categories, and age trends | `nobel_prize_data.csv` | Pandas, Plotly, Matplotlib, Seaborn |
| 7 | `Pandas - projects/` | Script counting Central Park squirrels by fur colour into `squirrel_count.csv` (weather-data exercises included, commented out) | `2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv`, `weather_data.csv` | Pandas |
| 8 | `Seaborn Linear Regression/` | Film budgets vs. revenue: data cleaning, bubble charts, and linear regression | `cost_revenue_dirty.csv` | Pandas, Seaborn, Matplotlib |
| 9 | `Study on Lego using Pandas/` | LEGO sets/themes/colours over time: groupby, aggregation, merges, dual-axis charts | `data/colors.csv`, `data/sets.csv`, `data/themes.csv` | Pandas, Matplotlib |
| 10 | `Visualizing Data using matpltlib/` | Programming-language popularity over time from post counts: pivoting, rolling means, line charts | (data loaded in-notebook) | Pandas, Matplotlib |

## Features

- Self-contained analyses: each folder carries its own dataset, so notebooks run without external downloads
- Completed notebooks with outputs saved, plus a per-folder `Readme.md` of learning points and techniques used
- Covers the core data-science workflow end to end: cleaning (NaNs, duplicates, type conversion), exploration (groupby, aggregation, merges), visualisation (Matplotlib, Seaborn, Plotly), and light statistics (KDEs, p-values, linear regression)

## Tech Stack

- Python 3, Jupyter Notebook
- pandas, NumPy, Matplotlib, Seaborn, Plotly, SciPy (subset per notebook)

## Project Structure

```text
Data Science/
├── Computation with NumPy/
│   ├── Computation_with_NumPy_and_N_Dimensional_Arrays_(complete).ipynb
│   ├── Readme.md
│   └── yummy_macarons.jpg
├── Data Exploration using Pandas/
│   ├── Data_Exploration_Pandas_College_Major_(complete).ipynb
│   ├── Readme.md
│   └── salaries_by_college_major.csv
├── Dr Semmelweis Analysis/
│   ├── Dr_Semmelweis_Handwashing_Discovery_(complete).ipynb
│   ├── README.md
│   ├── annual_deaths_by_clinic.csv
│   └── monthly_deaths.csv
├── Google Play Store Analysis/
│   ├── Google_Play_Store_App_Analytics_(complete).ipynb
│   ├── Readme.md
│   └── apps.csv
├── Google Trends Data Viz/
│   ├── Google_Trends_and_Data_Visualisation_(complete).ipynb
│   ├── Readme.md
│   └── data files/            # 5 CSVs (Bitcoin, Tesla, unemployment)
├── Nobel Prize Analysis/
│   ├── Nobel_Prize_Analysis_(complete).ipynb
│   ├── Readme.md
│   └── nobel_prize_data.csv
├── Pandas - projects/
│   ├── main.py                # Squirrel fur-colour counter
│   ├── README.md
│   ├── 2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv
│   ├── squirrel_count.csv     # Generated output
│   └── weather_data.csv
├── Seaborn Linear Regression/
│   ├── Seaborn_and_Linear_Regression_(complete).ipynb
│   ├── Readme.md
│   └── cost_revenue_dirty.csv
├── Study on Lego using Pandas/
│   ├── Lego_Analysis_for_Course_(completed).ipynb
│   ├── Readme.md
│   └── data/                  # colors.csv, sets.csv, themes.csv
└── Visualizing Data using matpltlib/
    ├── Programming_Languages_(complete).ipynb
    └── Readme.md
```

## Setup

```bash
pip install jupyter pandas numpy matplotlib seaborn plotly scipy
```

## How to Run

```bash
jupyter notebook
```

Open any `.ipynb` and run the cells top to bottom — run Jupyter from inside the analysis folder (or keep the notebook's working directory there) so the relative CSV paths resolve. The one script runs directly:

```bash
cd "Pandas - projects"
python main.py   # writes squirrel_count.csv
```

## Notes

- Notebooks are saved with their outputs, so they can be read as finished analyses without re-running.
- Several analyses follow exercises from the *100 Days of Code: The Complete Python Pro Bootcamp* (noted in the per-folder READMEs); datasets are the course datasets.
- There is no shared `requirements.txt`; the install line above covers every notebook.
