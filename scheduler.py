import time
import schedule
from batch_predict import run

INTERVAL_MINUTES = 5   # для демо можно поставить 1

run()  # первый запуск сразу
schedule.every(INTERVAL_MINUTES).minutes.do(run)
print(f"Scheduler started, every {INTERVAL_MINUTES} min. Ctrl+C to stop")

while True:
    schedule.run_pending()
    time.sleep(1)