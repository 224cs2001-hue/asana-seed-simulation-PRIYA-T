import uuid
from datetime import datetime, timedelta
import random

def uuid4():
    return str(uuid.uuid4())

def random_past_datetime(days=365):
    return datetime.now() - timedelta(days=random.randint(0, days))
