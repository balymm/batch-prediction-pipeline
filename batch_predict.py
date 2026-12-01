import sqlite3
from datetime import datetime
import joblib

DB = "batch.db"


def run():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    # берём только строки, для которых ещё нет предсказания
    rows = cur.execute("""
        SELECT id, sepal_length, sepal_width, petal_length, petal_width
        FROM input_data
        WHERE id NOT IN (SELECT id FROM predictions)
    """).fetchall()

    if not rows:
        print(f"[{datetime.now():%H:%M:%S}] no new data")
        conn.close()
        return

    model = joblib.load("model.joblib")
    ids = [r[0] for r in rows]
    X = [list(r[1:]) for r in rows]
    preds = model.predict(X)

    ts = datetime.now().isoformat(timespec="seconds")
    cur.executemany(
        "INSERT INTO predictions (id, prediction, prediction_timestamp) VALUES (?,?,?)",
        [(i, int(p), ts) for i, p in zip(ids, preds)],
    )
    conn.commit()
    conn.close()
    print(f"[{datetime.now():%H:%M:%S}] predicted {len(ids)} rows")


if __name__ == "__main__":
    run()