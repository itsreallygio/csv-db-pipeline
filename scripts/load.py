import os
import time
from contextlib import contextmanager

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

@contextmanager
def timer(label):
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    print(f"[TIMING] {label}: {elapsed:.3f}s")

class DatabaseLoader:

    # Store the database credentials
    def __init__(self, database, username, password, host="127.0.0.1", port=5432):
        self.database = database
        self.username = username
        self.password = password
        self.host = host
        self.port = port

        self.engine = self.connect()
    
    # Connect to the database (SQLAlchemy)
    def connect(self):
        url = URL.create(
            drivername="postgresql+psycopg2",
            username=self.username,
            password=self.password,
            host=self.host,
            port=self.port,
            database=self.database,
        )

        engine = create_engine(url)

        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        print(f"Connected to {self.database} on {self.host}:{self.port}")
        return engine

    # Load the data into PostgreSQL 
    def load_data(self, df, table_name):
        print(f"Loading {len(df)} rows into {table_name}")

        df.to_sql(table_name, self.engine, if_exists="replace", index=False)

        print("Loading complete.")
    
    # Verify the load (SQLAlchemy)
    def verify_load(self, table_name):
        print(f"Verifying load for {table_name}")

        query = text(f"SELECT COUNT(*) FROM {table_name}")

        with self.engine.connect() as connection:
            result = connection.execute(query)
            row_count = result.scalar()

        print(f"Rows in {table_name}: {row_count}")

        return row_count

if __name__ == "__main__":
    from extract import CSVExtractor
    from transform import DataTransformer

    pipeline_start = time.perf_counter()

    with timer("extract"):
        extractor = CSVExtractor(
            r"C:\Computer Science\Projects\csv-db-pipeline\data\raw\ai_student_impact_dataset.csv"
        )

    with timer("transform"):
        transformer = DataTransformer(extractor)
        cleaned_df = transformer.transform()

    extractor = CSVExtractor(
        r"C:\Computer Science\Projects\csv-db-pipeline\data\raw\ai_student_impact_dataset.csv"
    )

    #transformer = DataTransformer(extractor)
    #cleaned_df = transformer.transform()

    loader = DatabaseLoader(
        database=os.getenv("POSTGRES_DB", "student_analytics"),
        username=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", "4DareStuff!"),
        host=os.getenv("POSTGRES_HOST", "127.0.0.1"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
    )

    table_name = "ai_student_impact_data_table"

    loader.load_data(cleaned_df, table_name)
    loader.verify_load(table_name)
    
    print(f"[TIMING] total pipeline: {time.perf_counter() - pipeline_start:.3f}s")