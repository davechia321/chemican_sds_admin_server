import os
from hubspot.crm.contacts import (
    PublicObjectSearchRequest,
    SimplePublicObjectInput,
)
from hubspot import HubSpot


HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")
api_client = HubSpot(access_token=HUBSPOT_TOKEN)


def api_search_contact_by_email(mail):
    public_object_search_request = PublicObjectSearchRequest(
        properties=["email", "hs_lead_status"], query=mail
    )
    return api_client.crm.contacts.search_api.do_search(
        public_object_search_request=public_object_search_request
    )


def api_create_contact(properties):
    simple_public_object_input = SimplePublicObjectInput(properties=properties)
    try:
        return api_client.crm.contacts.basic_api.create(
            simple_public_object_input=simple_public_object_input
        )
    except Exception as e:
        print(f"Error creating contact: {e}")
        return None


def create_new_contact(mail, company, tel, firstname, lastname, service_name):
    new_contact_properties = {
        "email": mail,
        "company": company,
        "phone": tel,
        "firstname": firstname,
        "lastname": lastname,
        "contact_service": service_name,
        "lifecyclestage": "lead",
    }
    return api_create_contact(new_contact_properties)


def api_update_contact_status(contact_id, status):
    simple_public_object_input = SimplePublicObjectInput(
        properties={"hs_lead_status": status}
    )
    try:
        return api_client.crm.contacts.basic_api.update(
            contact_id=contact_id,
            simple_public_object_input=simple_public_object_input,
        )
    except Exception as e:
        print(f"Error updating contact status: {e}")
        return None


def update_hubspot_contact_status(
    company, department, jobtitle, firstname, lastname, mail, tel, status, service_name
):
    contact = api_search_contact_by_email(mail)
    contact_exists = contact.total > 0

    if contact_exists:
        contact_id = contact.results[0].id
        hs_lead_status = contact.results[0].properties["hs_lead_status"]
    else:
        contact = create_new_contact(
            mail=mail,
            company=company,
            tel=tel,
            firstname=firstname,
            lastname=lastname,
            service_name=service_name,
        )
        if contact is None:
            return "Error：詳細を確認してください"

        contact_id = contact.id
        hs_lead_status = contact.properties.get("hs_lead_status")

    # サインアップやSDSアップロード処理、かつリードステータスが未入力 or 無料サインアップの時のみステータス更新
    if (hs_lead_status is None or hs_lead_status == "NEW") and service_name == "無料プラン":
        updated_contact = api_update_contact_status(contact_id, status)
        if updated_contact is None:
            return "Error：詳細を確認してください"

    hubspot_url = f"https://app.hubspot.com/contacts/7072149/contact/{contact_id}"
    return hubspot_url
