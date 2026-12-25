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

    #connect to database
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
    # unregister temporary data files
    con.unregister("aws_data_table")
    con.unregister("azure_data_table")
    con.unregister("daily_users_table")

    # check tables in database
    table=con.execute("SHOW TABLES").fetch_df()
    print(table)

    #check count of rows in tables to verify all data is loaded
    for table_d in ["aws_dt","azure_dt","daily_user_dt"]:
        b=con.execute(f"""
                    SELECT COUNT(*) FROM {table_d}
                    """).fetchone()[0]
        print(f"count of rows in {table_d} is {b}")

    con.close()
    database_folder.mkdir(parents=True,exist_ok=True)
load_to_duckdb()