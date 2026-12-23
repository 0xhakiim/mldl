from src.data.preprocessing import load_raw_data

def main():
    dataframes = load_raw_data()
    for i, df in enumerate(dataframes):
        print(df.columns)
if __name__ == "__main__":
    main()