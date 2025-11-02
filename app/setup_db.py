import psycopg

user = "postgres"
password = "brian"
db_name="tinyurl"
table_name="urls"

try:
    conn = psycopg.connect(
        f"dbname=postgres user={user} password={password} host=localhost port=5432", autocommit=True
    )
    cur = conn.cursor()
    cur.execute(f"SELECT 1 FROM pg_database WHERE datname='{db_name}_db';")
    exists = cur.fetchone()
    if not exists:
        cur.execute(f"CREATE DATABASE {db_name};")
        print(f"Created database {db_name}")
    else:
        print(f"Databse {db_name} already exists")
except Exception as e:
    print("Error:", e)
finally:
    cur.close()

cur = conn.cursor()

# Create table
try:
    conn = psycopg.connect(
    f"dbname={db_name} user={user} password={password} host=localhost port=5432"
    )

    cur = conn.cursor()

    # Create a table
    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
        id SERIAL PRIMARY KEY,
        link VARCHAR(255) UNIQUE NOT NULL,
        shortened_url VARCHAR(255) TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT NOW()
    )
    """)
    conn.commit()
except Exception as e:
    print("Error:", e)
finally:
    cur.close()