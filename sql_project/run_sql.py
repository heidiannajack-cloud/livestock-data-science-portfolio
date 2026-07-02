import sqlite3, sys, pandas as pd

conn = sqlite3.connect("herd.db")
df = pd.read_sql_query(sys.argv[1], conn)
print(df.to_string(index=False))
print(f"\n({len(df)} rows)")
conn.close()