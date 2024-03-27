#!/bin/bash
export API_SERVER_PATH_PREFIX=$(gcloud secrets versions access latest --secret="API_SERVER_PATH_PREFIX")

export PROJECT_NAME=$(gcloud secrets versions access latest --secret="PROJECT_NAME")

export USERS_OPEN_REGISTRATION=false

export BIND=$(gcloud secrets versions access latest --secret="BIND")
