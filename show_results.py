import sqlite3

conn = sqlite3.connect("batch.db")
print("input_data:", conn.execute("SELECT COUNT(*) FROM input_data").fetchone()[0])
print("predictions:", conn.execute("SELECT COUNT(*) FROM predictions").fetchone()[0])
print()
for row in conn.execute("""
    SELECT i.id, i.sepal_length, i.sepal_width, i.petal_length, i.petal_width,
           p.prediction, p.prediction_timestamp
    FROM input_data i JOIN predictions p ON i.id = p.id
    ORDER BY p.prediction_timestamp DESC, i.id DESC LIMIT 15
"""):
    print(row)
conn.close()