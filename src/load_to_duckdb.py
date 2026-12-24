import duckdb
import pandas as pd 
from pathlib import Path

data_folder=Path("data/processed")
database_folder= Path("database")
database_file = database_folder/"database.duckdb"

def load_to_duckdb():

    aws_data= pd.read_csv(data_folder/"aws_billing_clean.csv")
    azure_data= pd.read_csv(data_folder/"azure_billing_clean.csv")
    daily_users_data= pd.read_csv(data_folder/"daily_users_clean.csv")

    con= duckdb.connect(database_file)

    con.register("aws_billing_data",aws_data)
    con.register("azure_billing_data",azure_data)
    con.register("daily_user_data",daily_users_data)
    
load_to_duckdb()