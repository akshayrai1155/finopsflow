
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

# Folder where generated files will be saved
raw_folder = Path("data/raw")
raw_folder.mkdir(parents=True, exist_ok=True)

start_date = date(2026, 12, 1)
total_days = 30
resources_per_service = 50

# Sample AWS accounts and Azure subscriptions
aws_accounts = [
    "100000000001",
    "100000000002",
    "100000000003",
]

azure_subscriptions = [
    "11111111-1111-1111-1111-111111111111",
    "22222222-2222-2222-2222-222222222222",
    "33333333-3333-3333-3333-333333333333",
]

# Generate AWS billing data

aws_services = ["EC2", "S3", "RDS", "Lambda", "CloudFront"]

aws_columns = [
    "lineItem/UsageStartDate",
    "lineItem/UsageAccountId",
    "lineItem/ProductCode",
    "lineItem/ResourceId",
    "product/region",
    "lineItem/UsageAmount",
    "lineItem/UsageUnit",
    "lineItem/UnblendedCost",
    "lineItem/CurrencyCode",
]

aws_rows = 0

with open(raw_folder / "aws_billing.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=aws_columns)
    writer.writeheader()

    for day in range(total_days):
        current_date = start_date + timedelta(days=day)

        for service in aws_services:
            for resource in range(1, resources_per_service + 1):

                writer.writerow({
                    "lineItem/UsageStartDate": current_date,
                    "lineItem/UsageAccountId": random.choice(aws_accounts),
                    "lineItem/ProductCode": service,
                    "lineItem/ResourceId": f"aws-{service.lower()}-{resource:03d}",
                    "product/region": random.choice([
                        "ap-south-1",
                        "us-east-1",
                        "eu-west-1"
                    ]),
                    "lineItem/UsageAmount": round(random.uniform(10, 100), 2),
                    "lineItem/UsageUnit": "GB" if service == "S3" else "Hours",
                    "lineItem/UnblendedCost": round(random.uniform(10, 180), 2),
                    "lineItem/CurrencyCode": "USD",
                })

                aws_rows += 1


# Generate Azure billing data

azure_services = [
    "Virtual Machines",
    "Storage",
    "SQL Database",
    "Functions",
    "CDN",
]

azure_columns = [
    "Date",
    "SubscriptionId",
    "ServiceName",
    "ResourceId",
    "ResourceLocation",
    "ConsumedQuantity",
    "ConsumedUnit",
    "CostInBillingCurrency",
    "BillingCurrency",
]

azure_rows = 0

with open(raw_folder / "azure_billing.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=azure_columns)
    writer.writeheader()

    for day in range(total_days):
        current_date = start_date + timedelta(days=day)

        for service in azure_services:
            for resource in range(1, resources_per_service + 1):

                cost = random.uniform(12, 190)

                # Add a cost spike on one day for testing alerts
                if day == 20 and service == "Virtual Machines":
                    cost *= 5

                writer.writerow({
                    "Date": current_date,
                    "SubscriptionId": random.choice(azure_subscriptions),
                    "ServiceName": service,
                    "ResourceId": f"azure-{service.lower().replace(' ', '-')}-{resource:03d}",
                    "ResourceLocation": random.choice([
                        "centralindia",
                        "eastus",
                        "westeurope"
                    ]),
                    "ConsumedQuantity": round(random.uniform(10, 100), 2),
                    "ConsumedUnit": "GB" if service == "Storage" else "Hours",
                    "CostInBillingCurrency": round(cost, 2),
                    "BillingCurrency": "USD",
                })

                azure_rows += 1


# Generate daily user data

user_columns = [
    "date",
    "active_users",
    "premium_users",
    "api_calls",
]

with open(raw_folder / "daily_users.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=user_columns)
    writer.writeheader()

    for day in range(total_days):
        current_date = start_date + timedelta(days=day)

        active_users = random.randint(1000, 2500)
        premium_users = random.randint(200, min(700, active_users))
        api_calls = random.randint(50000, 180000)

        writer.writerow({
            "date": current_date,
            "active_users": active_users,
            "premium_users": premium_users,
            "api_calls": api_calls,
        })


# Show generation summary

print("Data generation completed!")
print(f"AWS billing records: {aws_rows}")
print(f"Azure billing records: {azure_rows}")
print(f"Total billing records: {aws_rows + azure_rows}")
print(f"Daily user records: {total_days}")
print(f"Files saved in: {raw_folder}")
