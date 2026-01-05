from datetime import timedelta
import random

def workday_due_date(start, max_days=30):
    date = start + timedelta(days=random.randint(1, max_days))
    while date.weekday() >= 5:
        date += timedelta(days=1)
    return date
