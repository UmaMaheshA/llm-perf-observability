def normalize_metrics(dsl):
    """
    Normalize metric names only.
    DO NOT change intent / routing here.
    """

    fixed = []
    for m in dsl.get("metrics", []):
        if m in ["error","errorpercentage","error_percent","error_pct"]:
            fixed.append("error_pct")
        elif m in ["avg","average","avg_rt","avg_response_time","response"]:
            fixed.append("avg_rt")
        elif m in ["p90","p95","p99"]:
            fixed.append(m)
        elif m in ["throughput","tps"]:
            fixed.append("throughput")
        else:
            fixed.append(m)

    dsl["metrics"] = fixed
    return dsl
