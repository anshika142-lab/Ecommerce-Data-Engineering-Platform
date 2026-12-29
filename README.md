# Ecommerce Data Engineering Platform

An end-to-end data engineering project built using **PySpark, Databricks, Python, and GitHub Actions** to transform raw e-commerce data into structured, analytics-ready datasets.

## Project Overview

This project implements a multi-layer ETL pipeline using the Instacart Market Basket Analysis dataset. It demonstrates data ingestion, transformation, data quality validation, analytical data modelling, workflow orchestration, and automated testing.

The pipeline follows a **Bronze–Silver–Gold architecture** and is orchestrated using Databricks Workflows.

## Technologies Used

- **Python**
- **PySpark**
- **Databricks Free Edition**
- **Parquet**
- **GitHub**
- **GitHub Actions**
- **PyTest**

## Dataset

The project uses the Instacart Market Basket Analysis dataset, containing order, product, aisle, department, and customer-related information.

## Data Engineering Architecture

The project follows a Medallion-style architecture with three processing layers.

### 1. Bronze Layer – Data Ingestion
- Ingests six raw CSV datasets into Databricks.
- Stores the ingested datasets in Parquet format.
- Preserves the source data for downstream processing.

### 2. Silver Layer – Data Cleaning and Validation
- Standardizes data types.
- Handles expected null values.
- Checks duplicate records.
- Validates referential integrity between related datasets.
- Stores cleaned datasets in Parquet format.

### 3. Gold Layer – Analytics and Data Modelling
Creates analytics-ready fact, dimension, and aggregation tables.

**Fact table**
- `fact_order_products`

**Dimension tables**
- `dim_products`
- `dim_orders`
- `dim_users`

**Aggregation tables**
- `agg_product_performance`
- `agg_department_performance`
- `agg_order_time`
- `agg_user_behavior`

## Data Quality and Validation

The pipeline implements data quality checks across the Bronze, Silver, and Gold layers.

Validation includes:

- Record count verification.
- Duplicate record detection.
- Null value checks.
- Schema validation.
- Referential integrity checks.
- Duplicate order-product combination checks.

## Automated Testing and CI

The project uses **PyTest** for unit testing and **GitHub Actions** for Continuous Integration.

Automated tests validate:

- Record count checking functions.
- Duplicate detection functions.
- Null checking functions.
- Schema validation functions.

GitHub Actions automatically executes the test suite when changes are pushed to the main branch or a pull request is created.

## Workflow Orchestration

The ETL pipeline is orchestrated using **Databricks Workflows** with three dependent tasks:

1. `Bronze_Ingestion` – Loads raw CSV datasets and creates Bronze Parquet files.
2. `Silver_Transformation` – Cleans and validates the Bronze datasets.
3. `Gold_Transformation` – Builds analytical fact, dimension, and aggregation tables.

The tasks execute sequentially based on their dependencies.

## Project Status

| Component | Status |
|---|---|
| Bronze ingestion | Completed |
| Silver transformations | Completed |
| Gold data modelling | Completed |
| Databricks workflow orchestration | Completed |
| GitHub repository integration | Completed |
| PyTest unit tests | Passing |
| GitHub Actions CI | Passing |

## Future Enhancements

- Implement Databricks Asset Bundles for deployment automation.
- Expand automated data quality testing.
- Build an interactive Power BI dashboard.
- Improve pipeline parameterization and reusability.




