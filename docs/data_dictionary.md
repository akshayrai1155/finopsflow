# FinOpsFlow Data Dictionary

## AWS Billing Data

| Column | Meaning | Example |
|---|---|---|
| `lineItem/UsageStartDate` | Date when usage started | `2026-12-01` |
| `lineItem/UsageAccountId` | AWS account id | `100000000003` |
| `lineItem/ProductCode` | AWS service name | `EC2` |
| `lineItem/ResourceId` | AWS resource id | `aws-ec2-001` |
| `product/region` | AWS region | `ap-south-1` |
| `lineItem/UsageAmount` | Amount of resource usage | `12.25` |
| `lineItem/UsageUnit` | Usage measurement unit | `Hours` |
| `lineItem/UnblendedCost` | AWS cost in billing currency | `56` |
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

## Normalized Billing Data

The AWS and Azure billing datasets are converted into a common schema and combined into a single Parquet file `normalized_billing.parquet`

| Column | Meaning | Example |
|---|---|---|
| `ChargePeriodStart` | Date when billing usage started | `2026-12-01` |
| `SubAccountId` | AWS account ID or Azure subscription ID | `100000000003` |
| `ServiceName` | Standardized cloud service category | `Compute` |
| `ResourceId` | Unique cloud resource identifier | `aws-ec2-001` |
| `RegionName` | Standardized cloud region grouping | `india` |
| `ConsumedQuantity` | Amount of resource consumed | `12.25` |
| `ConsumedUnit` | Measurement unit of resource usage | `Hours` |
| `BilledCost` | Cost in the billing currency | `56.00` |
| `BillingCurrency` | Currency used for billing | `USD` |
| `ProviderName` | Cloud provider name | `AWS` |

## Standardization Rules

### 1. Service Mapping

AWS and Azure service names are mapped into common service categories.

| Original Service | Standardized Category |
|---|---|
| EC2 | Compute |
| Virtual Machines | Compute |
| S3 | Storage |
| Storage | Storage |
| RDS | Database |
| SQL Database | Database |
| Lambda | Serverless |
| Functions | Serverless |
| CloudFront | CDN |
| CDN | CDN |

### 2. Region Mapping

Cloud provider region names are mapped into broader regional groupings.

| Original Region | Standardized Region |
|---|---|
| us-east-1 | us east |
| eastus | us east |
| ap-south-1 | india |
| centralindia | india |
| eu-west-1 | europe west |
| westeurope | europe west |

### 3. Column Mapping

AWS and Azure billing columns are renamed into common column names.

| AWS Column | Azure Column | Normalized Column |
|---|---|---|
| `lineItem/UsageStartDate` | `Date` | `ChargePeriodStart` |
| `lineItem/UsageAccountId` | `SubscriptionId` | `SubAccountId` |
| `lineItem/ProductCode` | `ServiceName` | `ServiceName` |
| `lineItem/ResourceId` | `ResourceId` | `ResourceId` |
| `product/region` | `ResourceLocation` | `RegionName` |
| `lineItem/UsageAmount` | `ConsumedQuantity` | `ConsumedQuantity` |
| `lineItem/UsageUnit` | `ConsumedUnit` | `ConsumedUnit` |
| `lineItem/UnblendedCost` | `CostInBillingCurrency` | `BilledCost` |
| `lineItem/CurrencyCode` | `BillingCurrency` | `BillingCurrency` |

A `ProviderName` column is created to identify whether each billing record is from AWS or Azure.


Note- i am using the dataset contains synthetic billing data for development and testing. The normalization process creates a common schema inspired by FOCUS principles