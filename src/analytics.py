import duckdb

con= duckdb.connect("database/database.duckdb")
parquet_file= "data/processed/normalized_billing.parquet"

def dailycost():
    dailycostdata=con.execute(
        f"""
            SELECT ChargePeriodStart, ProviderName, SUM(BilledCost) AS Cost FROM read_parquet('{parquet_file}')
            GROUP BY ChargePeriodStart,ProviderName
            ORDER BY ChargePeriodStart,ProviderName;
        """
    ).fetch_df()
    # print daily cost
    print("daily cost\n",dailycostdata)

def monthlycost():
    monthlycostdata=con.execute(
            f"""
                SELECT DATE_TRUNC('month',ChargePeriodStart) AS BillingMonth, ProviderName, SUM(BilledCost) AS Cost FROM read_parquet('{parquet_file}')
                GROUP BY BillingMonth,ProviderName
                ORDER BY BillingMonth,ProviderName
            """
        ).fetch_df()
    # print monthly cost
    print("monthly cost\n",monthlycostdata)

def servicecost():
    servicecostdata=con.execute(
                f"""
                    SELECT ProviderName, ServiceName, SUM(BilledCost) AS TotalCost FROM read_parquet('{parquet_file}')
                    GROUP BY ServiceName,ProviderName
                    ORDER BY TotalCost DESC
                """
            ).fetch_df()
    # print monthly cost
    print("service cost\n",servicecostdata)

def highestspendingservice():
    highestspendingservicedata=con.execute(
                    f"""
                        SELECT ProviderName, ServiceName, SUM(BilledCost) AS TotalCost FROM read_parquet('{parquet_file}')
                        GROUP BY ServiceName,ProviderName
                        ORDER BY TotalCost desc limit 1;
                    """
                ).fetch_df()
    print("highest spending service\n",highestspendingservicedata)

def providercost():
    providercostdata = con.execute(
        f"""
            SELECT ProviderName,ROUND(SUM(BilledCost), 2) AS TotalCost FROM read_parquet('{parquet_file}')
            GROUP BY ProviderName
            ORDER BY TotalCost DESC;
        """
    ).fetch_df()

    print("provider cost\n",providercostdata)

def totalcost():
    totalcostdata = con.execute(
        f"""
            SELECT ROUND(SUM(BilledCost), 2) AS TotalCost FROM read_parquet('{parquet_file}')
        
        """
    ).fetch_df()

    print("total cost\n",totalcostdata)

dailycost()
highestspendingservice()
servicecost()
monthlycost()
providercost()
totalcost()