from src.config import RAW_DATA_DIR, CSV_FILES
import pandas as pd
def load_raw_data():
    return [pd.read_csv(file) for file in CSV_FILES]
if __name__ == "__main__":
    dataframes = load_raw_data()
    for i, df in enumerate(dataframes):
        print(f"DataFrame {i}:")
        print(df.head())
        print("\n")