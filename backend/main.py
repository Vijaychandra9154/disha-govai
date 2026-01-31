from fastapi import FastAPI
from sqlalchemy import create_engine, text
import pandas as pd

app = FastAPI(title="DISHA-GovAI")

DB_USER = "postgres"
DB_PASSWORD = "postgres123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "govai"

engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

@app.get("/")
def home():
    return {"status": "DISHA-GovAI backend running"}

@app.get("/cold-storage")
def get_cold_storage():
    query = """
    SELECT
        geo_name,
        metric_value,
        metric_unit
    FROM fact_governance_metrics
    WHERE dataset_id = 'cold_storage_facilities_for_horticulture_crops_capacity_in_tones_2019_20'
    ORDER BY metric_value DESC
    """
    df = pd.read_sql(query, engine)
    return df.to_dict(orient="records")
