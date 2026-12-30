import duckdb

con= duckdb.connect("database/database.duckdb")
parquet_file= "data/processed/normalized_billing.parquet"

def dailycost():
    dailycost=con.execute(
        f"""
            SELECT ChargePeriodStart, ProviderName, SUM(BilledCost) AS Cost FROM read_parquet('{parquet_file}')
            GROUP BY ChargePeriodStart,ProviderName
            ORDER BY ChargePeriodStart,ProviderName;
        """
    ).fetch_df()
    # print daily cost
    print("daily cost\n",dailycost)

def monthlycost():
    monthlycost=con.execute(
            f"""
                SELECT DATE_TRUNC('month',ChargePeriodStart) AS BillingMonth, ProviderName, SUM(BilledCost) AS Cost FROM read_parquet('{parquet_file}')
                GROUP BY BillingMonth,ProviderName
                ORDER BY BillingMonth,ProviderName
            """
        ).fetch_df()
    # print monthly cost
    print("monthly cost\n",monthlycost)

def servicecost():
    servicecost=con.execute(
                f"""
                    SELECT ProviderName, ServiceName, SUM(BilledCost) AS TotalCost FROM read_parquet('{parquet_file}')
                    GROUP BY ServiceName,ProviderName
                    ORDER BY TotalCost DESC
                """
            ).fetch_df()
    # print monthly cost
    print("service cost\n",servicecost)

def highestspendingservice():
    highestspendingservice=con.execute(
                    f"""
                        SELECT ProviderName, ServiceName, SUM(BilledCost) AS TotalCost FROM read_parquet('{parquet_file}')
                        GROUP BY ServiceName,ProviderName
                        ORDER BY TotalCost desc limit 1;
                    """
                ).fetch_df()
    print("highest spending service\n",highestspendingservice)

def providercost():
    provider_cost_data = con.execute(
        f"""
            SELECT ProviderName,ROUND(SUM(BilledCost), 2) AS TotalCost FROM read_parquet('{parquet_file}')
            GROUP BY ProviderName
            ORDER BY TotalCost DESC;
        """
    ).fetch_df()

    print("provider cost\n",provider_cost_data)


# dailycost()
highestspendingservice()
# servicecost()
# monthlycost()
# providercost()