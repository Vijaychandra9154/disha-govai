import pandas as pd
from sqlalchemy import create_engine

# =====================
# DATABASE CONFIG
# =====================
DB_USER = "postgres"
DB_PASSWORD = "postgres123"   # 🔴 replace this
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "govai"

engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# =====================
# LOAD AIKOSH DATASET
# =====================
df = pd.read_csv("../data/raw/aikosh_dataset.csv")

# =====================
# STANDARDIZE COLUMNS
# =====================
df = df.rename(columns={
    "Taluks": "geo_name",
    "Total_Capacity": "metric_value"
})

# =====================
# ADD GOVERNANCE METADATA
# =====================
df["geo_level"] = "TALUK"
df["geo_code"] = df["geo_name"]
df["department"] = "Horticulture / Agriculture"
df["program_or_scheme"] = "Cold Storage Infrastructure"
df["metric_type"] = "CAPACITY"
df["metric_name"] = "Cold Storage Capacity"
df["metric_unit"] = "TONNES"
df["data_source"] = "AIKosh"
df["dataset_id"] = "cold_storage_facilities_for_horticulture_crops_capacity_in_tones_2019_20"
df["confidence_score"] = 0.9

# =====================
# FINAL DATAFRAME
# =====================
final_df = df[[
    "geo_level",
    "geo_code",
    "geo_name",
    "department",
    "program_or_scheme",
    "metric_type",
    "metric_name",
    "metric_value",
    "metric_unit",
    "data_source",
    "dataset_id",
    "confidence_score"
]]

# =====================
# INSERT INTO DATABASE
# =====================
final_df.to_sql(
    "fact_governance_metrics",
    engine,
    if_exists="append",
    index=False
)

print("✅ AIKosh cold storage dataset loaded successfully")
