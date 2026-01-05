from faker import Faker
from utils.helpers import uuid4, random_past_datetime

fake = Faker()

TITLES = [
    "Software Engineer",
    "Senior Software Engineer",
    "Product Manager",
    "Engineering Manager",
    "Marketing Manager",
    "Operations Analyst"
]



def generate_users(cursor, n=10000):
    users = []
    for _ in range(n):
        users.append((
            uuid4(),                    # user_id
            fake.name(),                # full_name
            fake.email(),               # email
            fake.job(),                 # title
            fake.timezone(),            # timezone
            random_past_datetime(800)   # created_at
        ))

    cursor.executemany("""
        INSERT INTO users (
            user_id,
            full_name,
            email,
            title,
            timezone,
            created_at
        ) VALUES (?, ?, ?, ?, ?, ?)
    """, users)

    return [u[0] for u in users]

