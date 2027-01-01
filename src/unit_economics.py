import duckdb 

parquet_file= "data/processed/normalized_billing.parquet"
con= duckdb.connect("database/database.duckdb")
cost_per_day = con.execute(f"""
    select ChargePeriodStart,SUM(BilledCost) AS Total_Cost from read_parquet('{parquet_file}')
    group by ChargePeriodStart
    """).fetch_df()

daily_cost_per_user= con.execute(f"""
    select u.date,ROUND(c.Total_Cost/NULLIF(u.active_users,0),4) as cost_per_user from (select ChargePeriodStart,SUM(BilledCost) AS Total_Cost from read_parquet('{parquet_file}')
        group by ChargePeriodStart ) as c INNER JOIN daily_user_dt as u ON c.ChargePeriodStart=u.date""").fetch_df()

cost_per_api_call= con.execute(f"""
    select u.date,ROUND(c.Total_Cost/NULLIF(u.api_calls,0),4) as cost_per_api_call from (select ChargePeriodStart,SUM(BilledCost) AS Total_Cost from read_parquet('{parquet_file}')
        group by ChargePeriodStart ) as c INNER JOIN daily_user_dt as u ON c.ChargePeriodStart=u.date""").fetch_df()

cost_per_premium_user= con.execute(f"""
    select u.date,ROUND(c.Total_Cost/NULLIF(u.premium_users,0),4) as cost_per_premium_user from (select ChargePeriodStart,SUM(BilledCost) AS Total_Cost from read_parquet('{parquet_file}')
        group by ChargePeriodStart ) as c INNER JOIN daily_user_dt as u ON c.ChargePeriodStart=u.date""").fetch_df()


print("cost per day\n",cost_per_day)
print("daily cost per user\n",daily_cost_per_user)
print("cost per api call\n",cost_per_api_call)
print("cost per premium user\n",cost_per_premium_user)