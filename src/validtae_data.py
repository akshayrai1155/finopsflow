import pandas as pd 
from pathlib import Path 
def validate_data(file_path, file_name, date_column, cost_column, account_column):

    print("Validating data in",file_name)
    file_path = Path(file_path) 
    data_file = Path(file_path) / file_name
    data = pd.read_csv(data_file)

    # check if the file exists or not 
    print("checking if the file exists or not")
    if file_path.exists():
        print("file exists")
    else:
        print("file not exists")

    # check required columns exist in the file or not
    
    required_columns = [date_column, cost_column, account_column]
    columns = list(pd.read_csv(data_file).columns)

    print("validating required columns in the file")
    for col in required_columns:
        if col in columns:
            print(f"reuired column {col} is present in the file")
        else:
            print(f"reuired column {col} is not present in the file")

    # check invalid dates 
    print("validating dates in the file")
    dates = pd.to_datetime(data[date_column],errors="coerce")
    invalid_dates = dates.isna().sum()
    print("Invalid dates: ", invalid_dates)

    # check invalid and negetive costs 
    print("validating costs in the file")
    costs = pd.to_numeric(data[cost_column], errors="coerce")
    invalid_costs = costs.isna().sum()
    negetive_costs = (costs < 0).sum()
    print("Invalid costs : ", invalid_costs)
    print("Negative costs : ", negetive_costs)

    # check invalid accounts
    print("validating accounts in the file")
    invalid_accounts = data[account_column].isna().sum()
    print("Invalid accounts : ", invalid_accounts)

    # check duplicates in data
    print("validating duplicate data in the file")
    duplicates = data.duplicated().sum()
    print("Duplicate rows : ", duplicates)

    if invalid_dates == 0 and invalid_costs == 0 and negetive_costs == 0 and invalid_accounts == 0 and duplicates == 0:
        print("Data is valid")
    else:
        print("Need a review")
validate_data("data/raw", "aws_billing.csv", "lineItem/UsageStartDate", "lineItem/UnblendedCost", "lineItem/UsageAccountId")
validate_data("data/raw", "azure_billing.csv", "Date", "CostInBillingCurrency", "SubscriptionId")