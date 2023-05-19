#!/bin/bash

set -e

./scripts/deploy.frontend.sh stg

./scripts/deploy.backend.sh stg
