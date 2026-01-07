import psycopg2
import pandas as pd

def read_sql(sql):
    conn = psycopg2.connect(
        host="localhost",
        dbname="jmeter_db",
        user="ai_user",
        password="ai_pass"
    )
    df = pd.read_sql(sql, conn)
    conn.close()
    return df
