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


    # change azure columns names
    for old_name , new_name in azure_columns.items():
        con.execute(
        f"""ALTER TABLE azure_dt RENAME COLUMN "{old_name}" TO "{new_name}" """
        ).fetch_df()
    
    # describe schema of tables to compare
    aws = con.execute("DESCRIBE aws_dt").fetchdf()
    azure = con.execute("DESCRIBE azure_dt").fetchdf()

    # check aws and azure columns names
    print(aws.columns)
    print(azure.columns)

    # aws and azure schema
    print("AWS Schema ")
    print(aws)

    print("Azure Schema ")
    print(azure)

    services={

        "ec2": "Compute",
        "lambda": "Serverless",
        "rds": "Database",
        "s3": "Storage",
        "cloudfront": "CDN",
        "virtual machines": "Compute",
        "storage": "Storage",
        "sql database": "Database",
        "functions": "Serverless",
        "cdn": "CDN"
    }

    regions={
        "eastus": "us east",
        "us-east-1":"us east",
        "centralindia":"india",
        "westeurope":"europe west",
        "ap-south-1":"india",
        "eu-west-1":"europe west"
    }
    # change region name of aws region column to common region name
    aws=con.execute("""
        SELECT * FROM aws_dt
        """).fetch_df()
    aws["RegionName"]=aws["RegionName"] .str.strip() .str.lower().map(regions)

    # change region name of azure region column to common region name
    azure=con.execute("""
            SELECT * FROM azure_dt
            """).fetch_df()
    azure["RegionName"]=azure["RegionName"] .str.strip() .str.lower().map(regions)

    # change aws service name to common service name
    aws["ServiceName"]= aws["ServiceName"].str.strip().str.lower().map(services)
    
    # change azure service name to common service name
    azure["ServiceName"]= azure["ServiceName"].str.strip().str.lower().map(services)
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
            FROM aws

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
            FROM azure

        )
        TO '{output_file}'
        (FORMAT PARQUET)
    """)

normalize()
