import pandas as pd
from agents.llm_utils import get_llm
from langchain_core.prompts import PromptTemplate

def validate_data(file_path="data/sales.csv"):
    df = pd.read_csv(file_path)
    nulls = df.isnull().sum().sum()
    
    # LLM decides severity
    try:
        llm = get_llm()
        prompt = PromptTemplate.from_template(
            "You are a data validation expert. A dataset with {rows} rows has {nulls} missing values. "
            "Classify the severity of this issue as either 'LOW', 'MEDIUM', or 'HIGH'. "
            "Only return the severity word."
        )
        chain = prompt | llm
        severity = chain.invoke({"rows": len(df), "nulls": int(nulls)}).content.strip()
    except Exception as e:
        print(f"LLM Error in Validation: {e}")
        severity = "UNKNOWN"
    
    return {
        "status": "validated",
        "null_count": int(nulls),
        "severity": severity
    }
