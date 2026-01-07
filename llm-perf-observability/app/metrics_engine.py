import psycopg2

def run_sql(sql):
    conn = psycopg2.connect("dbname=jmeter_db user=umamahesha")
    cur = conn.cursor()
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols,r)) for r in cur.fetchall()]
