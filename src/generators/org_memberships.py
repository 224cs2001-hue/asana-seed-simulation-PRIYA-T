def generate_org_memberships(cursor, org_id, user_ids):
    rows = [(org_id, uid, "member", "2024-01-01") for uid in user_ids]
    cursor.executemany("""
        INSERT INTO organization_memberships VALUES (?, ?, ?, ?)
    """, rows)
