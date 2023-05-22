import os

from hubspot import HubSpot
from hubspot.crm.contacts import (PublicObjectSearchRequest,
                                  SimplePublicObjectInput)

HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")
api_client = HubSpot(access_token=HUBSPOT_TOKEN)


def api_search_contact_by_email(mail):
    public_object_search_request = PublicObjectSearchRequest(
        properties=["email", "hs_lead_status"], query=mail
    )
    return api_client.crm.contacts.search_api.do_search(
        public_object_search_request=public_object_search_request
    )


def create_new_contact(mail, company, phone, firstname, lastname, service_name):
    new_contact_properties = {
        "email": mail,
        "company": company,
        "phone": phone,
        "firstname": firstname,
        "lastname": lastname,
        "contact_service": service_name,
        "lifecyclestage": "lead",
    }
    simple_public_object_input = SimplePublicObjectInput(
        properties=new_contact_properties
    )
    try:
        return api_client.crm.contacts.basic_api.create(
            simple_public_object_input=simple_public_object_input
        )
    except Exception as e:
        print(f"Error creating contact: {e}")
        return None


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