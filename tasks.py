from celery_app import app
import time

@app.task(bind=True, queue='high_priority')
def high_priority(self, task_id):
    print(f"🚨 HIGH PRIORITY START {task_id}")
    time.sleep(2)  # 2 секунды выполнения
    print(f"✅ HIGH PRIORITY DONE {task_id}")
    return f"high_{task_id}"

@app.task(bind=True, queue='low_priority')
def low_priority(self, task_id):
    print(f"🐢 LOW PRIORITY START {task_id}")
    time.sleep(10)  # 10 секунд выполнения
    print(f"🆗 LOW PRIORITY DONE {task_id}")
    return f"low_{task_id}"
