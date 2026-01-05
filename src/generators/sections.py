from utils.helpers import uuid4

SECTIONS = ["Backlog", "In Progress", "Blocked", "Done"]

def generate_sections(cursor, project_ids):
    rows = []
    for pid in project_ids:
        for i, name in enumerate(SECTIONS):
            rows.append((uuid4(), pid, name, i))
    cursor.executemany("""
        INSERT INTO sections VALUES (?, ?, ?, ?)
    """, rows)
