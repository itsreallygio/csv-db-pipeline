from extract import CSVExtractor

class DataTransformer:
    def __init__(self, extractor):
        self.df = extractor.load_data()

    # formats column names 
    def clean_column_names(self):
        self.df.columns = (
            self.df.columns
            .str.lower()
            .str.strip()
            .str.replace(" ", "_")
        )
    
    # removes duplicates
    def remove_duplicates(self):
        before = len(self.df)

        self.df = self.df.drop_duplicates()

        after = len(self.df)

        dupe = before - after

        print(f"REMOVED {dupe} DUPLICATE ROWS")

    # save newly cleaned data
    def save_cleaned_data(self, output_path):
        self.df.to_csv(output_path, index=False)
    
    # cleans and returns df
    def transform(self):
        print(f"ROWS LOADED: {len(self.df)}")

        print(f"MISSING VALUES FOUND: {self.df.isnull().sum().sum()}")

        self.clean_column_names()
        self.remove_duplicates()

        print(f"FINAL ROWS: {len(self.df)}")
        
        return self.df

if __name__ == "__main__":
    extractor = CSVExtractor(
         r"C:\Computer Science\Projects\csv-db-pipeline\data\raw\ai_student_impact_dataset.csv"   
    )

    transformer = DataTransformer(extractor)

    cleaned_df = transformer.transform()

    print(cleaned_df.head())

    transformer.save_cleaned_data(
        r"C:\Computer Science\Projects\csv-db-pipeline\data\cleaned\ai_student_impact_dataset.csv"
    )
