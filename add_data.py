import sqlite3
import random

conn = sqlite3.connect("batch.db")
rows = [(round(random.uniform(4.3, 7.9), 1), round(random.uniform(2.0, 4.4), 1),
         round(random.uniform(1.0, 6.9), 1), round(random.uniform(0.1, 2.5), 1))
        for _ in range(5)]
conn.executemany(
    "INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width) VALUES (?,?,?,?)",
    rows,
)
conn.commit()
conn.close()
print("added 5 rows")