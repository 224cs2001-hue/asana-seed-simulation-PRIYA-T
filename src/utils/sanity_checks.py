def run_sanity_checks(cursor):

    cursor.execute("""
        SELECT COUNT(*) FROM tasks
        WHERE completed_at IS NOT NULL
        AND completed_at < created_at
    """)
    assert cursor.fetchone()[0] == 0


    cursor.execute("""
        SELECT COUNT(*) FROM tasks t
        LEFT JOIN sections s ON t.section_id = s.section_id
        WHERE s.section_id IS NULL
    """)
    assert cursor.fetchone()[0] == 0


    cursor.execute("""
        SELECT COUNT(*) FROM tasks
        WHERE assignee_id IS NULL
    """)
    assert cursor.fetchone()[0] > 0
