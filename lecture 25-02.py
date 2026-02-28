import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="college",
    user="postgres",
    password="postgres",
    port="5432"
)

print("Connected successfully!")

cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT
)
""")

conn.commit()
print("Table created successfully!")

#insert
cur.execute("INSERT INTO students (name, age) VALUES (%s, %s)", ("Urvashi", 25))

conn.commit()
print("Data inserted!")

#fetch data
cur.execute("SELECT * FROM students")

rows = cur.fetchall()

for row in rows:
    print(row)


cur.close()
conn.close()
