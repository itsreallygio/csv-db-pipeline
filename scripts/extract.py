import pandas as pd

class CSVExtractor:
    # Store the path to the CSV file
    def __init__(self, file_path):
        self.file_path = file_path

    # Read the CSV File and return a pandas df (DataFrame)
    def load_data(self):
        return pd.read_csv(self.file_path)

    # Display basic info (rows and dataset)
    def preview_data(self, rows = 5):
        df = self.load_data()
        print(df.head(rows))
        print(df.info())

if __name__ == "__main__":
    extractor = CSVExtractor(
        r"C:\Computer Science\Projects\csv-db-pipeline\data\raw\ai_student_impact_dataset.csv"
    )

    extractor.preview_data()

    df = extractor.load_data()
    print("\n", df.head())