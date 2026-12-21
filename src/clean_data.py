from pathlib import Path
import pandas as pd 

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")

def clean_billing_data(input_data, output_data, date_column, cost_column,account_column):
    input_path = raw_folder / input_data
    output_path = processed_folder / output_data

    data = pd.read_csv(input_path)
    original_rows = len(data)

    # convert dates into date format

    data[date_column] = pd.to_datetime(data[date_column],format = "%Y-%m-%d",errors= "coerce")

    # convert cost into numeric values 
    data[cost_column]  = pd.to_numeric(data[cost_column],errors= "coerce")

    # remove negative cost
    data = data[data[cost_column] >= 0]

    # remove rows with invalid value in date ,cost or account column
    data = data.dropna(subset=[date_column,cost_column,account_column ])

    # fill Unknown in invalid location column 
    for column in ["product/region", "ResourceLocation"]:
        if column in data.columns:
            data[column] = data[column].fillna("Unknown")

    # remove duplicate rows 
    data= data.drop_duplicates()

    data.to_csv(output_path , index = False)

    removed_rows = (original_rows-len(data))
    print(f"data {input_data}")
    print(f"original rows {original_rows}")
    print(f"removed rows {removed_rows}")
    print(f"cleaned rows {len(data)}")
    print(f"saved to {output_path}")

# clean_billing_data("aws_billing.csv", "aws_billing_clean.csv", "lineItem/UsageStartDate", "lineItem/UnblendedCost", "lineItem/UsageAccountId")
# clean_billing_data("azure_billing.csv", "azure_billing_clean.csv", "Date", "CostInBillingCurrency", "SubscriptionId")