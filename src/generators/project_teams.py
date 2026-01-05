import random

def assign_project_teams(cursor, project_ids, team_ids):
    rows = []
    for pid in project_ids:
        if random.random() < 0.3:
            continue  # personal project
        for tid in random.sample(team_ids, random.randint(1, 2)):
            rows.append((pid, tid))
    cursor.executemany("""
        INSERT INTO project_teams VALUES (?, ?)
    """, rows)
