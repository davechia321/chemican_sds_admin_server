#! /usr/bin/env bash
set -e
cd ../..

python app/app/tests_pre_start.py

bash ./scripts/test.sh "$@"
