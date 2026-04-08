# data-engineering-pipeline
Production-grade data pipeline with Snowflake, dbt, Airflow
-Please find the Production-Grade Data Pipeline (Snowflake + dbt + Airflow)

-Go through the Overview
This project demonstrates a real-world modern data stack:
Python ETL (API ingestion)
Snowflake (Data Warehouse)
dbt (Transformations with SCD2)
Airflow (Orchestration)
Docker (Containerization)

-The simple Architecture
API → Python ETL → Snowflake (RAW) → dbt (STAGING → MARTS) → BI

-Features Included below
Incremental loading
SCD Type 2 implementation
Error handling & logging
Modular architecture
Production-ready structure

-Run and Compile
docker-compose up --build
