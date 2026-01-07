from .sql_runner import ask_db

df = ask_db("Which top one transaction have less p99 latency. Provde full trasaction details including all the metrics.")
print(df)


