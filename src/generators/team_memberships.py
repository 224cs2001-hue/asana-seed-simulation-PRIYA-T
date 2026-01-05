import random

def generate_team_memberships(cursor, team_ids, user_ids):
    rows = []
    for uid in user_ids:
        for tid in random.sample(team_ids, k=random.randint(1, 2)):
            rows.append((tid, uid, "member"))
    cursor.executemany("""
        INSERT INTO team_memberships VALUES (?, ?, ?)
    """, rows)
