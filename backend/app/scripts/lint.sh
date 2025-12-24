#!/usr/bin/env bash

set -x
cd ..

# mypy app
autoflake --remove-all-unused-imports --recursive --remove-unused-variables --in-place app --exclude=__init__.py
# black app
isort --recursive app
flake8
