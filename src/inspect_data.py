import pandas as pd 

# Read and inspect the aws data

aws_file = "data/raw/aws_billing.csv"

aws_data = pd.read_csv(aws_file)

print(aws_data.shape) # print shape of aws file
print(list(aws_data.columns)) # print list of columns of aws file
print(aws_data.dtypes) # print data types of columns in aws file
print(aws_data.head()) # print data of aws file
print(aws_data.isnull().sum()) # print missing values in aws file
print(aws_data.duplicated().sum()) # print no. of duplicate values in aws file

# Read and inspect the azure data

azure_file = "data/raw/azure_billing.csv"

azure_data = pd.read_csv(azure_file)

print(azure_data.shape) # print shape oazure file
print(list(azure_data.columns)) # print list of columns oazure file
print(azure_data.dtypes) # print data types of columns iazure file
print(azure_data) # print data oazure file
print(azure_data.isnull().sum()) # print missing values in azure file
print(azure_data.duplicated().sum()) # print duplicate values in azure file

# Read and inspect the daily users data

daily_users_file = "data/raw/daily_users.csv"

dudata = pd.read_csv(daily_users_file)
print(list(dudata.columns)) # print list of columns of daily users file
print(dudata.shape) # print shape of daily users file
print(dudata.dtypes) # print data types of columns in daily users file
print(dudata.isnull().sum()) # print missing values in daily users file
print(dudata.duplicated().sum()) # print duplicate values in daily users file