from typing import Dict, Any

def normalize_metrics(dsl: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ensure the DSL has a valid structure and normalized metrics.
    """
    if "metrics" not in dsl:
        dsl["metrics"] = []
    
    # Ensure metrics is a list
    if isinstance(dsl["metrics"], str):
        dsl["metrics"] = [dsl["metrics"]]
        
    return dsl
