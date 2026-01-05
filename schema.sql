PRAGMA foreign_keys = ON;



CREATE TABLE organizations (
    org_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    domain TEXT,
    created_at TIMESTAMP
);

CREATE TABLE users (
    user_id TEXT PRIMARY KEY,
    full_name TEXT,
    email TEXT,
    title TEXT,
    timezone TEXT,
    created_at TIMESTAMP
);

CREATE TABLE organization_memberships (
    org_id TEXT,
    user_id TEXT,
    role TEXT,
    joined_at TIMESTAMP,
    PRIMARY KEY (org_id, user_id),
    FOREIGN KEY (org_id) REFERENCES organizations(org_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);


CREATE TABLE teams (
    team_id TEXT PRIMARY KEY,
    org_id TEXT,
    name TEXT,
    function TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (org_id) REFERENCES organizations(org_id)
);

CREATE TABLE team_memberships (
    team_id TEXT,
    user_id TEXT,
    role TEXT,
    PRIMARY KEY (team_id, user_id),
    FOREIGN KEY (team_id) REFERENCES teams(team_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- ======================
-- Projects
-- ======================

CREATE TABLE projects (
    project_id TEXT PRIMARY KEY,
    org_id TEXT,
    name TEXT,
    project_type TEXT,
    status TEXT,
    start_date DATE,
    end_date DATE,
    created_at TIMESTAMP,
    FOREIGN KEY (org_id) REFERENCES organizations(org_id)
);

CREATE TABLE project_teams (
    project_id TEXT,
    team_id TEXT,
    PRIMARY KEY (project_id, team_id),
    FOREIGN KEY (project_id) REFERENCES projects(project_id),
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);



CREATE TABLE sections (
    section_id TEXT PRIMARY KEY,
    project_id TEXT,
    name TEXT,
    position INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

CREATE TABLE tasks (
    task_id TEXT PRIMARY KEY,
    section_id TEXT,
    parent_task_id TEXT,
    assignee_id TEXT,
    name TEXT,
    description TEXT,
    due_date DATE,
    priority TEXT,
    status TEXT,
    created_at TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (section_id) REFERENCES sections(section_id),
    FOREIGN KEY (assignee_id) REFERENCES users(user_id),
    FOREIGN KEY (parent_task_id) REFERENCES tasks(task_id)
);


CREATE TABLE comments (
    comment_id TEXT PRIMARY KEY,
    task_id TEXT,
    author_id TEXT,
    body TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (author_id) REFERENCES users(user_id)
);



CREATE TABLE custom_field_definitions (
    field_id TEXT PRIMARY KEY,
    name TEXT,
    field_type TEXT,
    project_id TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

CREATE TABLE custom_field_values (
    task_id TEXT,
    field_id TEXT,
    value TEXT,
    PRIMARY KEY (task_id, field_id),
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (field_id) REFERENCES custom_field_definitions(field_id)
);



CREATE TABLE tags (
    tag_id TEXT PRIMARY KEY,
    org_id TEXT,
    name TEXT,
    FOREIGN KEY (org_id) REFERENCES organizations(org_id)
);

CREATE TABLE task_tags (
    task_id TEXT,
    tag_id TEXT,
    PRIMARY KEY (task_id, tag_id),
    FOREIGN KEY (task_id) REFERENCES tasks(task_id),
    FOREIGN KEY (tag_id) REFERENCES tags(tag_id)
);
