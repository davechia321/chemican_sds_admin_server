#!/usr/bin/env bash

set -x
cd ..

# mypy app
black  --line-length 88 app
isort --recursive app
flake8
