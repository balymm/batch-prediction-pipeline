# Batch Prediction Pipeline

Practical Task 7. Iris model (from Practical Task 6) runs on data from a SQLite database on a schedule.

## Files

- `setup_db.py` - creates tables `input_data`, `predictions` and fills input data
- `batch_predict.py` - reads new rows, loads `model.joblib`, writes predictions with timestamp
- `scheduler.py` - runs batch_predict every 5 minutes (schedule library)
- `add_data.py` - adds new rows to simulate incoming data
- `show_results.py` - prints predictions

## Run

```
pip install -r requirements.txt
python setup_db.py
python scheduler.py
```

In another terminal: `python add_data.py` to add new data.