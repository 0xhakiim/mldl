# mldl: Network Intrusion Detection (CIC-IDS2017)

## Setup

Requires [uv](https://docs.astral.sh/uv/getting-started/installation/) and Python 3.13+ (uv can install it for you).

```bash
git clone https://github.com/0xhakiim/mldl.git
cd mldl
uv sync
```

## Data

1. Create the data folders:

```bash
mkdir -p data/raw data/processed
```

2. Download `MachineLearningCSV.zip` from the bottom of the [CIC-IDS2017 page](https://www.unb.ca/cic/datasets/ids-2017.html).
3. Unzip it and put the 8 CSV files directly in `data/raw/` (no subfolder).

## Run

Run from the project root.

```bash
# Check that the data loads (prints the columns of each file)
uv run python -m src.main

# Explore and merge the data
uv run jupyter notebook src/main.ipynb
```

Running all cells of the notebook writes `data/processed/merged_data.parquet`.
