#! /usr/bin/env bash
cd ..

source ./config/env.sh
source ./config/env.test.sh

# Let the DB start
alembic upgrade head

# 戻すときはこっち
# alembic downgrade -1
