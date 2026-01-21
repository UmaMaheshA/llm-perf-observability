def resolve_window(win: str):
    # Handle specific run windows
    if win == "last_6_months":
        return "start_time >= NOW() - INTERVAL '6 months'"
    
    if win == "last_1":
        return "test_run_id = (SELECT MAX(test_run_id) FROM jmeter_results.aggregate_metrics)"
    
    if win == "last_2":
        return "test_run_id = (SELECT MAX(test_run_id) - 1 FROM jmeter_results.aggregate_metrics)"
    
    if win == "last_3":
        return "test_run_id = (SELECT MAX(test_run_id) - 2 FROM jmeter_results.aggregate_metrics)"
    
    # Default to last run
    return "test_run_id = (SELECT MAX(test_run_id) FROM jmeter_results.aggregate_metrics)"
