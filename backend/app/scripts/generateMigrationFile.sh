#! /usr/bin/env bash
cd ..

set -a
source .dev.env
set +a

# Let the DB start
alembic revision -m "$1"
