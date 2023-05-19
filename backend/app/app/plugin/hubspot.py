import os
from hubspot.crm.contacts import (
    PublicObjectSearchRequest,
    SimplePublicObjectInput,
)
from hubspot import HubSpot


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


def create_contact(properties):
    simple_public_object_input = SimplePublicObjectInput(properties=properties)
    try:
        return api_client.crm.contacts.basic_api.create(
            simple_public_object_input=simple_public_object_input
        )
    except Exception as e:
        print(f"Error creating contact: {e}")
        return None


def update_contact_status(contact_id, status):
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
    company, department, jobtitle, firstname, lastname, mail, tel, status
):
    contact = search_contact_by_email(mail)
    contact_exists = contact.total > 0

    if contact_exists:
        contact_id = contact.results[0].id
        hs_lead_status = contact.results[0].properties["hs_lead_status"]
    else:
        new_contact_properties = {
            "email": mail,
            "company": company,
            "phone": tel,
            "firstname": firstname,
            "lastname": lastname,
            "contact_service": service_name,
            "lifecyclestage": "lead",
        }
        contact = create_contact(new_contact_properties)
        if contact is None:
            return "Error：詳細を確認してください"

        contact_id = contact.id
        hs_lead_status = contact.properties.get("hs_lead_status")

    if hs_lead_status is None or hs_lead_status == "NEW":
        updated_contact = update_contact_status(contact_id, status)
        if updated_contact is None:
            return "Error：詳細を確認してください"

    hubspot_url = f"https://app.hubspot.com/contacts/7072149/contact/{contact_id}"
    return hubspot_url
