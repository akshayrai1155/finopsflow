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


def user_data_clean():
    input_path= raw_folder / "daily_users.csv"
    output_path= processed_folder / "daily_users_clean.csv"

    data = pd.read_csv(input_path)
    original_rows = len(data)
    dates_column= data["date"]

    # convert date into date format
    data["date"]= pd.to_datetime(dates_column,format="%Y-%m-%d", errors= "coerce")

    numeric_columns=["active_users","premium_users","api_calls"]

    # convert numerical values into numeric format 
    for column in numeric_columns:
        data[column]= pd.to_numeric(data[column], errors="coerce")

    # drop invalid rows
    data = data.dropna(subset=["date"]+numeric_columns)

    # check and remove values < 0 
    data=data[(data["active_users"]>=0) & (data["premium_users"]>=0) & (data["api_calls"]>=0)]

    # drop duplicates
    data= data.drop_duplicates()
    
    removed_rows=original_rows-(len(data))
    data.to_csv(output_path, index= False)

    print(input_path)
    print(f"original rows {original_rows}")
    print(f"removed rows {removed_rows}")
    print(f"Cleaned rows {len(data)}")
    print(f"Saved to {output_path}")



clean_billing_data("aws_billing.csv", "aws_billing_clean.csv", "lineItem/UsageStartDate", "lineItem/UnblendedCost", "lineItem/UsageAccountId")
clean_billing_data("azure_billing.csv", "azure_billing_clean.csv", "Date", "CostInBillingCurrency", "SubscriptionId")
user_data_clean()