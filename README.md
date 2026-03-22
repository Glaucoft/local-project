# 📊 Telecom Customer Churn - Data Engineering Pipeline

## 🚀 Overview

This project demonstrates an end-to-end **Data Engineering pipeline** built entirely in a **local environment**, simulating modern data architectures.

The pipeline ingests raw data, processes it through a data lake, transforms it into a data warehouse, and visualizes insights through an interactive dashboard.

-----------------------------------------------------------------------------

## 🏗️ Architecture

Raw Data (CSV)
   ↓
Ingestion (Python)
   ↓
Data Lake (Parquet)
   ↓
Transformation (DuckDB)
   ↓
Data Warehouse (DuckDB)
   ↓
Dashboard (Streamlit)

-----------------------------------------------------------------------------

## 🧰 Tech Stack

* Python
* Pandas
* DuckDB
* Parquet
* Streamlit
* Git

-----------------------------------------------------------------------------

## 📂 Project Structure

data/
  raw/
  lake/
  warehouse/

src/
  ingest.py
  transform.py
  load.py

sql/
  transformations.sql

dashboard/
  app.py

-----------------------------------------------------------------------------
## ⚠️ Data
Data files are not included in this repository.
They are automatically downloaded using the ingestion pipeline.
Kaggle API - https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md
workaround (manual download): https://www.kaggle.com/datasets/blastchar/telco-customer-churn


## ⚙️ How to Run

python -m venv venv
source venv/bin/activate  # Linux
venv\Scripts\activate     # Windows

pip install pandas duckdb pyarrow streamlit

### 1. Install dependencies

pip install -r requirements.txt
pip install kagglehub

Ctrl + Shift + P → Python: Select Interpreter
./venv/Scripts/python.exe

### 2. Run pipeline

python src/ingest.py
python src/transform.py
python src/load.py

### 3. Launch dashboard

streamlit run dashboard/app.py

-----------------------------------------------------------------------------

## 📊 Dashboard

The interactive dashboard was built using Streamlit and provides analytical insights into customer churn:

- **Churn Distribution (Bar Chart)**  
  Visual representation of churn vs non-churn customers

- **Customer Lifetime Analysis (Line Chart)**  
  Churn patterns across customer tenure

- **Demographic Analysis (Bar Chart)**  
  Churn comparison by gender

- **Revenue Behavior (Charges Analysis)**  
  Relationship between monthly charges and churn

These visualizations help identify patterns and potential drivers of customer attrition.

-----------------------------------------------------------------------------
-----------------------------------------------------------------------------

## 🎯 Objective

The goal of this project is to simulate a real-world **data pipeline**, applying concepts of:

* Data ingestion
* Data lake architecture
* Data warehousing
* Data transformation
* Data visualization

-----------------------------------------------------------------------------

## 📌 Future Improvements

* Add orchestration with Prefect or Airflow
* Implement real-time ingestion
* Deploy to cloud (AWS/GCP/OCI)
* Add machine learning model for churn prediction

-----------------------------------------------------------------------------

## 👨‍💻 Author

Glauco Furtado Tanaka