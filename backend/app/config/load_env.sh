#!/bin/bash
export API_SERVER_HOST=$(gcloud secrets versions access latest --secret="API_SERVER_HOST")
export API_SERVER_PATH_PREFIX=$(gcloud secrets versions access latest --secret="API_SERVER_PATH_PREFIX")

export BACKEND_CORS_ORIGINS=$(gcloud secrets versions access latest --secret="BACKEND_CORS_ORIGINS")
export PROJECT_NAME=$(gcloud secrets versions access latest --secret="PROJECT_NAME")

export SMTP_TLS=true
export SMTP_PORT=$(($(gcloud secrets versions access latest --secret="SMTP_PORT")))
export SMTP_HOST=$(gcloud secrets versions access latest --secret="SMTP_HOST")
export SMTP_USER=$(gcloud secrets versions access latest --secret="SMTP_USER")
export SMTP_PASSWORD=$(gcloud secrets versions access latest --secret="SMTP_PASSWORD")
export EMAILS_FROM_EMAIL=$(gcloud secrets versions access latest --secret="EMAILS_FROM_EMAIL")
export EMAILS_FROM_NAME=$(gcloud secrets versions access latest --secret="EMAILS_FROM_NAME")

export USERS_OPEN_REGISTRATION=false

export SENTRY_DSN=""

export SMTP_HOST="$SMTP_HOST"

export QUOTATION_STARTER=https://docs.google.com/spreadsheets/d/1lap0yI7MJn0VHKr7D6jjK6BDSO7EsMoQNo-bzkX1DBQ/export?format=pdf
export QUOTATION_BUSINESS=https://docs.google.com/spreadsheets/d/1lOq0l6zmm1KM0gBAf1gpuhh9odan_3zsLHurBCXzZik/export?format=pdf
export QUOTATION_ENTERPRISE=https://docs.google.com/spreadsheets/d/1KnDIBUNy27iOvnSICujcLrMS-qJjUND_f3iQW7HPiBM/export?format=pdf
