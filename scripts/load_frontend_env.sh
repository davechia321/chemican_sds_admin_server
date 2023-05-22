export VUE_APP_NAME="ケミカン"
 
# ここから下はそのうち消す
export VUE_APP_DOMAIN_PROD=$(gcloud secrets versions access latest --secret="VUE_APP_DOMAIN_PROD")
export VUE_APP_DOMAIN_STAG=$(gcloud secrets versions access latest --secret="VUE_APP_DOMAIN_STAG")
export VUE_APP_DOMAIN_DEV=$(gcloud secrets versions access latest --secret="VUE_APP_DOMAIN_DEV")
export VUE_APP_DOMAIN_TEST=$(gcloud secrets versions access latest --secret="VUE_APP_DOMAIN_TEST")
 
export VUE_APP_QUOTATION_STARTER=https://docs.google.com/spreadsheets/d/1lap0yI7MJn0VHKr7D6jjK6BDSO7EsMoQNo-bzkX1DBQ/export?format=pdf
export VUE_APP_QUOTATION_BUSINESS=https://docs.google.com/spreadsheets/d/1lOq0l6zmm1KM0gBAf1gpuhh9odan_3zsLHurBCXzZik/export?format=pdf
export VUE_APP_QUOTATION_ENTERPRISE=https://docs.google.com/spreadsheets/d/1KnDIBUNy27iOvnSICujcLrMS-qJjUND_f3iQW7HPiBM/export?format=pdf
 
#VUE_APP_GOOGLE_APPLICATION_CREDENTIALS="serviceAccount/dev.json"
#VUE_APP_GOOGLE_STORAGE_BUCKET="sds-scan-dev"
 
export VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY=$(gcloud secrets versions access latest --secret="VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY")
 
export VUE_APP_UPLOAD_EXCEL_TEMPLATE=https://docs.google.com/spreadsheets/d/1p07_8Woto1Pmv8WT4sthZa4jMbYeF9H4OEBiT9tmdCA/edit?usp=sharing
 
export VUE_APP_SERVICE_HELP_DOCUMENT="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/view?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton"
 
export VUE_APP_CONTACT_PAGE=https://goodmoneyger.zendesk.com/hc/ja/requests/new

export ALLOWEDIP=$(gcloud secrets versions access latest --secret="ALLOWEDIP")