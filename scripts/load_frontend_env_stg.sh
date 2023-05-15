export NODE_ENV=production
 
export VUE_APP_ENV=staging
export VUE_APP_DOMAIN=$(gcloud secrets versions access latest --secret="VUE_APP_DOMAIN_STAG")
 
export VUE_APP_STRIPE_PAYMENT_DASHBOARD_URL=$(gcloud secrets versions access latest --secret="VUE_APP_STRIPE_PAYMENT_DASHBOARD_URL")
export VUE_APP_STRIPE_API_PUBLIC_KEY=$(gcloud secrets versions access latest --secret="VUE_APP_STRIPE_API_PUBLIC_KEY")
 
# 毎日支払いのプラン(テスト用)
export VUE_APP_STRIPE_PRICE_FREE=$(gcloud secrets versions access latest --secret="TEST_STRIPE_PRICE_FREE")
export VUE_APP_STRIPE_PRICE_STANDARD=$(gcloud secrets versions access latest --secret="TEST_STRIPE_PRICE_STARTER")
export VUE_APP_STRIPE_PRICE_SPECIAL=$(gcloud secrets versions access latest --secret="TEST_STRIPE_PRICE_BUSINESS")
 
export VUE_APP_SLACK_WEBHOOK_URL_SDS=$(gcloud secrets versions access latest --secret="SLACK_WEBHOOK_URL_LOG")
