import os
from hubspot.crm.contacts import (
    PublicObjectSearchRequest,
    SimplePublicObjectInput,
)
from hubspot import HubSpot


def update_hubspot_contact_status(
    company, department, jobtitle, firstname, lastname, mail, tel, status
):
    HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")
    api_client = HubSpot(access_token=HUBSPOT_TOKEN)
    service_name = "無料プラン"

    def search_contact_by_email(mail):
        public_object_search_request = PublicObjectSearchRequest(
            properties=["email", "hs_lead_status"], query=mail
        )
        return api_client.crm.contacts.search_api.do_search(
            public_object_search_request=public_object_search_request
        )

    # リスト内にcontactが存在するか判定
    contact = search_contact_by_email(mail)
    if contact.total > 0:
        contact_id = contact.results[0].id
        hs_lead_status = contact.results[0].properties["hs_lead_status"]

    if contact.total == 0:
        # 連絡先が存在しない場合、新しい連絡先を作成
        simple_public_object_input = SimplePublicObjectInput(
            properties={
                "email": mail,
                "company": company,
                "phone": tel,
                "firstname": firstname,
                "lastname": lastname,
                "contact_service": service_name,
                "lifecyclestage": "lead",
            }
        )
        try:
            contact = api_client.crm.contacts.basic_api.create(
                simple_public_object_input=simple_public_object_input
            )
            # 連絡先が存在する場合、連絡先IDと現在のステータスを取得
            contact_id = contact.id
            hs_lead_status = contact.properties.get("hs_lead_status")
        except Exception as e:
            print(f"Error creating contact: {e}")
            return "Error：詳細を確認してください"

    # ステータスがNoneまたは"NEW（無料登録済）"の場合にのみ更新
    if hs_lead_status is None or hs_lead_status == "NEW":
        simple_public_object_input = SimplePublicObjectInput(
            properties={
                "hs_lead_status": status,
            }
        )
        try:
            api_client.crm.contacts.basic_api.update(
                contact_id=contact_id,
                simple_public_object_input=simple_public_object_input,
            )
        except Exception as e:
            print(f"Error updating contact status: {e}")
            return "Error：詳細を確認してください"

    hubspot_url = f"https://app.hubspot.com/contacts/7072149/contact/{contact_id}"
    return hubspot_url
