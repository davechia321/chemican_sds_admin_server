#! /usr/bin/env bash
cd ..

source ./config/env.sh
source ./config/env.dev.sh

# Let the DB start
alembic revision -m "$1"
