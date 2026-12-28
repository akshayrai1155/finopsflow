import pandas as pd
import duckdb
from pathlib import Path
database = Path("database/database.duckdb")

output_file = "data/processed/normalized_billing.parquet"
def normalize():
    con = duckdb.connect(database)
    # aws columns to standard column names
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
    # azure columns to standard column names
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

    # cahnge aws column names
    for old_name , new_name in aws_columns.items():
        con.execute(
        f"""ALTER TABLE aws_dt RENAME COLUMN "{old_name}" TO "{new_name}" """
        ).fetch_df()

    # check column names
    aws = con.execute(
        """SELECT * FROM aws_dt LIMIT 5 """
    ).fetch_df()

    # change azure columns names
    for old_name , new_name in azure_columns.items():
        con.execute(
        f"""ALTER TABLE azure_dt RENAME COLUMN "{old_name}" TO "{new_name}" """
        ).fetch_df()
    # check azure columns names
    azure = con.execute(
            """select * from azure_dt limit 5 """
        ).fetch_df()

    print(aws.columns)
    print(azure.columns)
    
    # describe schema of tables to compare
    aws = con.execute("DESCRIBE aws_dt").fetchdf()
    azure = con.execute("DESCRIBE azure_dt").fetchdf()

    print("AWS Schema ")
    print(aws)

    print("Azure Schema ")
    print(azure)

    # combine both tables into one parquet file
    con.execute(f"""
        COPY ( SELECT
                CAST(ChargePeriodStart AS DATE) AS ChargePeriodStart,
                CAST(SubAccountId AS VARCHAR) AS SubAccountId,
                ServiceName,
                ResourceId,
                RegionName,
                ConsumedQuantity,
                ConsumedUnit,
                BilledCost,
                BillingCurrency,
                'AWS' AS ProviderName
            FROM aws_dt

            UNION ALL

            SELECT
                CAST(ChargePeriodStart AS DATE) AS ChargePeriodStart,
                CAST(SubAccountId AS VARCHAR) AS SubAccountId,
                ServiceName,
                ResourceId,
                RegionName,
                ConsumedQuantity,
                ConsumedUnit,
                BilledCost,
                BillingCurrency,
                'Azure' AS ProviderName
            FROM azure_dt

        )
        TO '{output_file}'
        (FORMAT PARQUET)
    """)

    a= con.execute(
        """
            SELECT
                ProviderName,
                COUNT(*) AS total_records
                FROM read_parquet("data/processed/normalized_billing.parquet")
                GROUP BY ProviderName;
            """
    ).fetch_df()
    print(a)
normalize()
