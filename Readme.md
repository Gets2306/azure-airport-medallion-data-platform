# Azure Airport Data Platform – Medallion Architecture

This repository demonstrates an enterprise-scale Azure data platform designed for airport operational analytics, passenger profiling, and retail performance insights.

The platform integrates multiple operational systems such as:

- Flight Information Display System (FIDS)
- Flight Information Resource Tool (FLIRT)
- POS retail systems
- Xilnex retail platform
- SAP finance systems
- Message queue streams
- Flat file operational datasets

The platform follows a Medallion Architecture using Azure Data Factory, Azure Databricks, Azure Data Lake Storage Gen2, and Delta Lake.

---

## Architecture

Bronze Layer  
Raw ingestion of source data from operational systems.

Silver Layer  
Data cleansing, schema enforcement, deduplication, and enrichment.

Gold Layer  
Business-level curated datasets used for analytics, machine learning, and dashboards.

---

## Key Capabilities

- Multi-source ingestion pipelines
- Batch micro ingestion from Event Hub
- Delta Lake storage with ACID guarantees
- Passenger profiling and retail analytics
- Passenger traffic forecasting using ARIMA
- Retail demand prediction using XGBoost
- REST APIs powering React dashboards
- Data governance with encryption and masking
- Change Data Capture using Delta Lake
- Partition optimization for large datasets

---

## Technology Stack

Azure Data Factory  
Azure Databricks (PySpark)  
Azure Data Lake Storage Gen2  
Delta Lake  
Azure SQL Analytics  
Azure Machine Learning  
Azure Key Vault  
Azure Purview  
React dashboards

---

## Business Impact

Reduced operational analytics latency by 20%.

Improved retail metric accuracy by 25%.

Enabled predictive forecasting for airline incentive planning.