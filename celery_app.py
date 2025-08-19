from celery import Celery

app = Celery('tasks',
             broker='redis://localhost:6379/0',
             backend='redis://localhost:6379/1',
             include=['tasks'])

# Настройки для периодических задач (Celery Beat)
app.conf.task_queues = {
    'high_priority': {
        'exchange': 'priority',
        'routing_key': 'high',
    },
    'low_priority': {
        'exchange': 'priority',
        'routing_key': 'low',
    }
}
