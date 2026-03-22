CREATE OR REPLACE TABLE churn_clean AS
SELECT 
    gender,
    SeniorCitizen,
    tenure,
    MonthlyCharges,
    TotalCharges,
    Churn
FROM read_parquet('data/lake/telco.parquet');