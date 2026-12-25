import duckdb
import pandas as pd
from pathlib import Path

data_folder=Path("data/processed")
database_folder=Path("database")
database_file=Path(database_folder/"database.duckdb")

def load_to_duckdb():

    aws_data= pd.read_csv(data_folder/"aws_billing_clean.csv")
    azure_data= pd.read_csv(data_folder/"azure_billing_clean.csv")
    daily_users_data= pd.read_csv(data_folder/"daily_users_clean.csv")

    con= duckdb.connect(database_file)

    con.register("aws_data_table",aws_data)
    con.register("azure_data_table",azure_data)
    con.register("daily_users_table", daily_users_data)

    con.execute("""
                    CREATE OR REPLACE TABLE aws_dt AS
                    SELECT * FROM aws_data_table
                """)


    con.execute("""
                    CREATE OR REPLACE TABLE azure_dt AS
                    SELECT * FROM azure_data_table
                """)

    con.execute("""
                    CREATE OR REPLACE TABLE daily_user_dt AS 
                    SELECT * FROM daily_users_table
                """)
    table=con.execute("SHOW TABLES").fetch_df()
    print(table)

load_to_duckdb()