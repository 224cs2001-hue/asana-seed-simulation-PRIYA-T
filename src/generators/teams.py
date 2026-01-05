from utils.helpers import uuid4
from datetime import datetime

TEAM_DEFS = [
    ("Platform Engineering", "Engineering"),
    ("Product Engineering", "Engineering"),
    ("Marketing", "Marketing"),
    ("Operations", "Operations")
]

def generate_teams(cursor, org_id):
    teams = []
    for name, function in TEAM_DEFS:
        tid = uuid4()
        teams.append((tid, org_id, name, function, datetime.now()))
    cursor.executemany("""
        INSERT INTO teams VALUES (?, ?, ?, ?, ?)
    """, teams)
    return [t[0] for t in teams]
