# Instacart Data Ingestion Pipeline

A Python-based incremental data pipeline that replicates simulated Instacart order data from a source PostgreSQL database into a separate analytical database.

## Features

- Incremental extraction using timestamp-based watermarks.
- Memory-efficient batch processing using server-side cursors.
- Idempotent loading using PostgreSQL upserts.
- Persistent watermark management across pipeline executions.
- Transaction-based loading to prevent premature watermark advancement.

## Architecture

```mermaid
flowchart LR
    A[Source PostgreSQL] --> B[Python Pipeline]
    B --> C[Destination PostgreSQL]
    B <--> D[Watermark File]
```

## Tech Stack

- Python
- PostgreSQL
- Psycopg 3
- Docker
- SQL

## How It Works

1. Read the previously saved watermark.
2. Extract new and modified records in batches.
3. Insert or update records in the destination database.
4. Track the maximum processed timestamp.
5. Commit the destination transaction.
6. Persist the updated watermark for the next execution.

## Future Improvements

- Automated ingestion using dlt and Airbyte.
- Data warehousing with Snowflake.
- Data transformations using dbt.
- Pipeline orchestration using Apache Airflow.
- Improved error handling and monitoring.

## Project Status

The manual ingestion pipeline is complete and tested. Integration with industry-standard data engineering tools is planned.