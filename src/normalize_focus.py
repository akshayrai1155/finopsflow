import pandas as pd
import duckdb
from pathlib import Path
database = Path("database/database.duckdb")

def normalize():
    con = duckdb.connect(database)

    aws_columns={
        "lineItem/UsageStartDate": "ChargePeriodStart",
        "lineItem/UsageAccountId": "SubAccountId",
        "lineItem/ProductCode": "ServiceName",
        "lineItem/ResourceId": "ResourceId",
        "product/region": "RegionName",
        "lineItem/UsageAmount": "ConsumedQuantity",
        "lineItem/UsageUnit": "ConsumedUnit",
        "lineItem/UnblendedCost": "BilledCost",
        "lineItem/CurrencyCode": "BillingCurrency"
        }

    azure_columns={
        "Date":"ChargePeriodStart",
        "SubscriptionId":"SubAccountId",
        "ServiceName":"ServiceName",
        'ResourceId':"ResourceId",
        "ResourceLocation":"RegionName",
        "ConsumedQuantity":"ConsumedQuantity",
        "ConsumedUnit":"ConsumedUnit",
        "CostInBillingCurrency":"BilledCost",
        "BillingCurrency":"BillingCurrency"
    }

    # change column names of aws_dt
    for old_name , new_name in aws_columns.items():
        con.execute(
        f"""ALTER TABLE aws_dt RENAME COLUMN "{old_name}" TO "{new_name}" """
        ).fetch_df()

    aws = con.execute(
        """SELECT * FROM aws_dt LIMIT 5 """
    ).fetch_df()

    # change column names in azure_dt
    for old_name , new_name in azure_columns.items():
        con.execute(
        f"""ALTER TABLE azure_dt RENAME COLUMN "{old_name}" TO "{new_name}" """
        ).fetch_df()

    azure = con.execute(
            """select * from azure_dt limit 5 """
        ).fetch_df()

    print(aws.columns)
    print(azure.columns)

normalize()
