from utils.helpers import uuid4
from datetime import datetime

def generate_organization(cursor):
    org_id = uuid4()
    cursor.execute("""
        INSERT INTO organizations VALUES (?, ?, ?, ?)
    """, (org_id, "Acme Cloud Inc", "acmecloud.com", datetime.now()))
    return org_id
