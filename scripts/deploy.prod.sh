#!/bin/bash

set -e

./scripts/deploy.frontend.sh prod

./scripts/deploy.backend.sh prod
