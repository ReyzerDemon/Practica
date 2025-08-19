from tasks import high_priority, low_priority
import time

# Запуск 3 долгих низкоприоритетных задач
for i in range(1000):
    low_priority.delay(i+1)
    print(f"Sent LOW priority task {i+1}")

time.sleep(3)  # Ждем 3 секунды

# Запуск 3 высокоприоритетных задач
for i in range(100):
    high_priority.delay(i+1)
    print(f"Sent HIGH priority task {i+1}")
#dasda