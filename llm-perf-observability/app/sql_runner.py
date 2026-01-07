import psycopg2
import os

PG_HOST = "localhost"
PG_PORT = "5432"
PG_DB   = "jmeter_db"
PG_USER = "umamahesha"
# PG_PASS = os.getenv("PG_PASS", "postgres")

def run_sql(sql: str):
    conn = psycopg2.connect(
        host=PG_HOST,
        port=PG_PORT,
        dbname=PG_DB,
        user=PG_USER,
        # password=PG_PASS
    )
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    columns = [d[0] for d in cur.description]
    conn.close()
    return rows, columns
