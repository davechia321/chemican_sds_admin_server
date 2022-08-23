#! /usr/bin/env bash
source ./config/env.sh

cd ../../app

# Let the DB start
python app/backend_pre_start.py

# Run migrations
alembic upgrade head

# Create initial data in DB
python app/initial_data.py
