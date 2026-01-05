from utils.helpers import uuid4
from datetime import datetime, timedelta
import random

PROJECT_NAMES = [
    "Q1 Platform Stability",
    "Mobile Performance Sprint",
    "Customer Onboarding Revamp",
    "Website Conversion Optimization"
]

def generate_projects(cursor, org_id):
    rows = []
    for name in PROJECT_NAMES:
        start = datetime.now() - timedelta(days=random.randint(30, 180))
        pid = uuid4()
        rows.append((
            pid,
            org_id,
            name,
            "Sprint",
            "Active",
            start.date(),
            (start + timedelta(days=30)).date(),
            start
        ))
    cursor.executemany("""
        INSERT INTO projects VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)
    return [r[0] for r in rows]
