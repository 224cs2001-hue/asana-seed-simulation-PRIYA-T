import sqlite3

from generators.organizations import generate_organization
from generators.users import generate_users
from generators.org_memberships import generate_org_memberships
from generators.teams import generate_teams
from generators.team_memberships import generate_team_memberships
from generators.projects import generate_projects
from generators.project_teams import assign_project_teams
from generators.sections import generate_sections
from generators.tasks import generate_tasks
from utils.sanity_checks import run_sanity_checks

conn = sqlite3.connect("output/asana_simulation.sqlite")
cursor = conn.cursor()

with open("schema.sql") as f:
    cursor.executescript(f.read())

org_id = generate_organization(cursor)
user_ids = generate_users(cursor, 10000)
generate_org_memberships(cursor, org_id, user_ids)

team_ids = generate_teams(cursor, org_id)
generate_team_memberships(cursor, team_ids, user_ids)

project_ids = generate_projects(cursor, org_id)
assign_project_teams(cursor, project_ids, team_ids)

generate_sections(cursor, project_ids)

cursor.execute("SELECT section_id FROM sections")
section_ids = [r[0] for r in cursor.fetchall()]

generate_tasks(cursor, section_ids, user_ids)


generate_tasks(cursor, section_ids, user_ids)

run_sanity_checks(cursor)

conn.commit()
conn.close()
