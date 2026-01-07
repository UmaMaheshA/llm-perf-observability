from db_reader import read_sql

print(read_sql("SELECT * FROM jmeter_results.aggregate_metrics LIMIT 5"))
