This repository contains code to generate a realistic, synthetic dataset simulating an Asana-like project management workspace. The dataset is designed to serve as seed data for reinforcement learning (RL) environments that evaluate computer-use agents operating within enterprise software.

The simulation represents a large B2B SaaS organization and captures core entities such as organizations, users, teams, projects, tasks, and collaboration artifacts, with an emphasis on structural and behavioral realism.

## Repository Structure

asana-seed-simulation/
├── README.md
├── requirements.txt
├── schema.sql
├── src/
│ ├── main.py
│ ├── generators/
│ ├── utils/
│ └── sanity_checks.py
├── prompts/
└── output/

## Setup and Execution

### 1. Install dependencies

pip install -r requirements.txt

### 2. Generate the dataset

python src/main.py
