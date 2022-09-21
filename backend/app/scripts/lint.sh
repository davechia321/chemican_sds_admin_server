#!/usr/bin/env bash

set -x
cd ..

# mypy app
autoflake --remove-all-unused-imports --recursive --remove-unused-variables --in-place app --exclude=__init__.py
black  --line-length 88 app
isort --recursive app
flake8
