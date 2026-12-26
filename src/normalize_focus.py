import pandas as pd
import duckdb
from pathlib import Path
database = Path("database/database.duckdb")

def normalize():
    con = duckdb.connect(database)
    aws = con.execute(
        """select * from aws_dt limit 5 """
    ).fetch_df()

    azure = con.execute(
            """select * from azure_dt limit 5 """
        ).fetch_df()
    con.close()
    print(aws)
    print(azure)
normalize()