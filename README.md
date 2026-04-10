# Medallion Data Pipeline

This repository implements a data pipeline based on the Medallion Architecture (Bronze, Silver, Gold) using Python, PostgreSQL and Parquet.

The pipeline covers data ingestion, transformation and loading into a relational database for analytical purposes.

---

## Architecture

The pipeline is organized into three layers:

- **Bronze (raw)**  
  Ingestion of raw data from CSV files and external API.

- **Silver (validated)**  
  Data cleaning, normalization and conversion to Parquet format.

- **Gold (enriched)**  
  Data loading into PostgreSQL and exposure for analytical queries.

---

## Data Flow

**Ingestion**
- Reads source data from CSV files  
- Retrieves CEP data from external API  
- Stores raw datasets in the Bronze layer  

**Transformation**
- Converts CSV/JSON files to Parquet  
- Standardizes data types  
- Removes duplicate records  
- Writes processed data to the Silver layer  

**Loading**
- Reads Parquet datasets  
- Creates database tables dynamically  
- Inserts data into PostgreSQL  

**Analysis**
- Executes SQL queries from the Gold layer  
- Loads results into DataFrame  
- Produces basic visualizations  

---

## Technologies

- Python  
- Pandas  
- PostgreSQL  
- Docker  
- Parquet  
- SQLAlchemy  
- Requests  

---

## Project Structure

├── 01 bronze-raw/
├── 02 silver-validated/
├── 03 gold-enriched/
├── get_data.py
├── normalize_data.py
├── populate_db.py
├── db.py
├── docker-compose.yml
└── data-view.ipynb


---

## How to Run

### Start PostgreSQL
docker-compose up -d

### Ingest data
python get_data.py

### Transform data
python normalize_data.py

### Load data into database
python populate_db.py


### Run analysis

Open:

Run analysis:

Open `data-view.ipynb`

---

## Notes

- Tables are created with generic column types (TEXT) for simplicity  
- Data insertion is performed row by row and is not optimized for large datasets  
- File paths are configured for local execution  

---

## Scope

This project focuses on:

- Implementation of Medallion Architecture  
- End-to-end data pipeline structuring  
- Data transformation and persistence  
- Integration between Python and PostgreSQL  
