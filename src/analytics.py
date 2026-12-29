import duckdb

con= duckdb.connect("database/database.duckdb")
parquet_file= "data/processed/normalized_billing.parquet"

def dailycost():
    dailycost=con.execute(
        f"""
            SELECT ChargePeriodStart, ProviderName, SUM(BilledCost) AS Cost FROM read_parquet('{parquet_file}')
            group by ChargePeriodStart,ProviderName
            order by ChargePeriodStart,ProviderName
        """
    ).fetch_df()
    print(dailycost)
dailycost()
