# FinOpsFlow Data Dictionary

## AWS Billing Data
2026-12-01,100000000003,EC2,aws-ec2-001,ap-south-1,12.25,Hours,56.75,USD
| Column | Meaning | Example |
|---|---|---|
| `lineItem/UsageStartDate` | Date when usage started | `2026-12-01` |
| `lineItem/UsageAccountId` | AWS account id | `100000000003` |
| `lineItem/ProductCode` | AWS service name | `EC2` |
| `lineItem/ResourceId` | AWS resource id | `aws-ec2-001` |
| `product/region` | AWS region | `ap-south-1` |
| `lineItem/UsageAmount` | Amount of resource usage | `12.25` |
| `lineItem/UsageUnit` | Usage measurement unit | `Hours` |
| `lineItem/UnblendedCost` | AWS cost in billing currency | `56.75` |
| `lineItem/CurrencyCode` | Billing currency | `USD` |

## Azure Billing Data

| Column | Meaning | Example |
|---|---|---|
| `Date` | Billing date | `2026-12-01` |
| `SubscriptionId` | Azure subscription id | `22222222-2222-2222-2222-222222222222` |
| `ServiceName` | Azure service name | `Virtual Machines` |
| `ResourceId` | Azure resource id | `azure-virtual-machines-001` |
| `ResourceLocation` | Azure region | `centralindia` |
| `ConsumedQuantity` | Amount of resource usage | `85.44` |
| `ConsumedUnit` | Usage measurement unit | `Hours` |
| `CostInBillingCurrency` | Azure cost in billing currency | `172.59` |
| `BillingCurrency` | Billing currency | `USD` |

## Daily User Data

| Column | Meaning | Example |
|---|---|---|
| `date` | Activity date | `2026-12-01` |
| `active_users` | Total active users | `2231` |
| `premium_users` | Total Premium users | `398` |
| `api_calls` | Number of API calls | `123679` |