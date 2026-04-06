import psycopg2

conn = psycopg2.connect(
    host="foody-db.cefi04we8rlv.us-east-1.rds.amazonaws.com",
    database="postgres",  # default DB
    user="postgres",
    password="soham_305",
    port="5432"
)

conn.autocommit = True
cur = conn.cursor()

cur.execute("CREATE DATABASE foody_db;")

print("Database created successfully!")

cur.close()
conn.close()