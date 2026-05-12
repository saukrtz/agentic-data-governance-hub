import pandas as pd

def ingest_data(file_path="data/sales.csv"):
    try:
        df = pd.read_csv(file_path)
        return {
            "status": "success",
            "rows": len(df),
            "columns": list(df.columns)
        }
    except Exception as e:
        return {
            "status": "failed",
            "error": str(e)
        }
