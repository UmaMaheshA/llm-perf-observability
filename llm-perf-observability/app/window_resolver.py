def resolve_window(win: str):
    # Only trend / compare should use multi-run windows.
    if win == "last_6_months":
        return "start_time >= NOW() - INTERVAL '6 months'"

    # Everything else must be last run ONLY
    return "test_run_id = (SELECT MAX(test_run_id) FROM jmeter_results.aggregate_metrics)"
