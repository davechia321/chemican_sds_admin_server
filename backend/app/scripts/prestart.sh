#! /usr/bin/env bash
cd ..

set -a
source .dev.env
set +a

# Let the DB start
python app/backend_pre_start.py

# Run migrations
alembic upgrade head

# Create initial data in DB
python app/initial_data.py