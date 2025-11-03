# CI pytest 実行用のダミー環境変数
ENV=test
ORIGIN_URL=http://localhost:8080
ADMIN_FRONTEND_URL=http://localhost:8080
DEFAULT_MODULE_NAME=app.main
MODULE_NAME=app.main
VARIABLE_NAME=app.main
APP_MODULE=app.main

SECRET_KEY=dummy
FIRST_SUPERUSER=f-oda@good-mgr.com
FIRST_SUPERUSER_PASSWORD=dummy
FIRST_SUPERUSER_COMPANY_UUID=3b6ebc95-8028-e250-1141-e6311abcd385

SDS_GOLANG_API=http://localhost:9000
SDS_SCAN_API=http://localhost:8001

GOOGLE_STORAGE_BUCKET=sds-scan-dev

SENDGRID_API_KEY=dummy
STRIPE_SECRET_KEY=dummy

SLACK_WEBHOOK_URL_REGISTRATION=dummy
SLACK_WEBHOOK_URL_PLAN=dummy
SLACK_WEBHOOK_URL_LOG=dummy
SLACK_WEBHOOK_URL_INQUIRY=dummy
SLACK_WEBHOOK_URL_SDS=dummy
SLACK_WEBHOOK_URL_GENERAL_CHANNEL=dummy
SLACK_WEBHOOK_URL_DYNAMIC_LIST=dummy


AWS_SES_REGION=ap-northeast-1
AWS_SES_ACCESS_KEY=dummy
AWS_SES_SECRET_KEY=dummy

API_SERVER_HOST=http://localhost
API_SERVER_PATH_PREFIX=/api/v1

#BACKEND_CORS_ORIGINS='["http://localhost", "http://localhost:4200", "http://localhost:3000", "http://localhost:8080", "http://localhost:8180", "https://localhost", "https://localhost:4200", "https://localhost:3000", "https://localhost:8080", "http://dev.sdsocr.com", "https://stag.sdsocr.com", "https://sdsocr.com", "http://local.dockertoolbox.tiangolo.com", "http://localhost.tiangolo.com"]'
PROJECT_NAME=sdsocr

EMAILS_FROM_EMAIL="info.dev@sdsocr.com"
EMAILS_FROM_NAME="SDS-OCR(dev)"

HUBSPOT_TOKEN=dummy
HUBSPOT_COMPANY_ID=dummy

CLOUD_TASKS_DYNAMIC_LIST_QUEUE=dummy
BACKEND_API_URL=https://example.com

# 2024-01-17追加
BOT_USER_UUID=35cccf3c-d1b3-4707-99c1-ece631a5a7db

#2024-02-26追加
OKTA_LOGIN_URL=https://chemican.okta.com

# 2024-05-08追加
PDF_ANALYSIS_PUB_SUB_PROJECT_ID=sds-scan
PDF_ANALYSIS_PUB_SUB_TOPIC_ID=stg-pdf-analysis-topic
SDS_SCAN_PDF_ANALYSIS_SERVICE_ACCOUNT="{}"

# 2024-06-24追加
OKTA_CLIENT_ID=dummy
OKTA_ISSUER=https://chemican.okta.com
OKTA_AUDIENCE=https://chemican.okta.com
OKTA_API_KEY=dummy
OKTA_GROUP_ID_ADMIN='["00g1pbbld6ojkUKOA1d8","00g1pwvnkykOLrxO51d8","00g1pbbmnl2et6yE31d8","00g1pbbje6wl92G5f1d8"]'
OKTA_GROUP_ID_ASSISTANT='["00g1pbbk94wvqRMZI1d8"]'
OKTA_GROUP_ID_SUPERVISOR='["00g1qnpiiwlRpCSur1d8"]'
OKTA_GROUP_ID_MANAGER='["00g1qnpj5igAFIbGZ1d8"]'


# 2025-01-17 added
PDF_ANALYSIS_CLOUD_TASKS_PROJECT_ID=sds-scan
PDF_ANALYSIS_CLOUD_TASKS_LOCATION=us-central1
PENDING_PDFANALYSIS_QUEUE_NAME=dev-pending-pdfanalysis-queue
PDF_ANALYSIS_EXECUTION_URL=https://example.com
GOOGLE_CLOUD_PROJECT_ID=sds-scan
ACCESS_LOG_PUBSUB_TOPIC_ID=test_topic
CLERK_SECRET_KEY=dummy

# 2025-11-01 added
SDS_EXPORT_CREATE_SIMPLE_API=http://localhost:8001