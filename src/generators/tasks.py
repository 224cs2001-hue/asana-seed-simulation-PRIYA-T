from utils.helpers import uuid4
from utils.dates import workday_due_date
import random
from datetime import datetime, timedelta

TASK_NAMES = [
    "Fix authentication bug",
    "Improve API performance",
    "Update documentation",
    "Prepare release checklist"
]

def generate_tasks(cursor, section_ids, user_ids, n=30):
    rows = []
    force_unassigned = True  # guarantee at least one

    for sid in section_ids:
        for _ in range(n):
            created = datetime.now()
            completed = random.random() > 0.3

            if force_unassigned:
                assignee = None
                force_unassigned = False
            else:
                assignee = random.choice(user_ids) if random.random() > 0.2 else None

            rows.append((
                uuid4(),
                sid,
                None,
                assignee,
                random.choice(TASK_NAMES),
                None,
                workday_due_date(created),
                random.choice(["Low", "Medium", "High"]),
                "Completed" if completed else "In Progress",
                created,
                created + timedelta(days=5) if completed else None
            ))

    cursor.executemany("""
        INSERT INTO tasks (
            task_id,
            section_id,
            parent_task_id,
            assignee_id,
            name,
            description,
            due_date,
            priority,
            status,
            created_at,
            completed_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, rows)

