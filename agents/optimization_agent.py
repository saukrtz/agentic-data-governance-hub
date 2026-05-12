import json
import re
from agents.llm_utils import get_llm
from langchain_core.prompts import PromptTemplate

def optimize_pipeline(validation_info):
    try:
        llm = get_llm()
        prompt = PromptTemplate.from_template(
            "You are a data optimization agent. Given the following validation info: {validation_info}, "
            "recommend a partition strategy and a compression format in JSON format with keys 'partition_strategy' and 'compression'. "
            "Output ONLY the raw JSON object, without any markdown formatting, backticks, or additional text."
        )
        chain = prompt | llm
        response = chain.invoke({"validation_info": str(validation_info)}).content.strip()
        
        # Parse JSON robustly
        match = re.search(r'\{.*\}', response, re.DOTALL)
        if match:
            response = match.group(0)
        recommendation = json.loads(response)
    except Exception as e:
        print(f"LLM Error in Optimization: {e}")
        recommendation = {
            "partition_strategy": "date_partition",
            "compression": "snappy",
            "error": str(e)
        }
    
    return recommendation
