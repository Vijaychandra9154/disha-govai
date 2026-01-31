import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://postgres:YOUR_DB_PASSWORD@localhost:5432/govai")

df = pd.read_sql("SELECT geo_name, metric_value FROM fact_governance_metrics", engine)

# Identify low-capacity hotspots (bottom 25%)
threshold = df["metric_value"].quantile(0.25)

df["is_hotspot"] = df["metric_value"] < threshold

hotspots = df[df["is_hotspot"]]

print("Identified Hotspot Taluks:")
print(hotspots)
