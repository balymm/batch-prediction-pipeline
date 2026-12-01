import sqlite3
from sklearn.datasets import load_iris

conn = sqlite3.connect("batch.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS input_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sepal_length REAL,
    sepal_width REAL,
    petal_length REAL,
    petal_width REAL
)""")

cur.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY,
    prediction INTEGER,
    prediction_timestamp TEXT
)""")

X, _ = load_iris(return_X_y=True)
cur.execute("SELECT COUNT(*) FROM input_data")
if cur.fetchone()[0] == 0:
    cur.executemany(
        "INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width) VALUES (?,?,?,?)",
        [tuple(float(v) for v in row) for row in X[:20]],
    )

conn.commit()
conn.close()
print("DB ready")