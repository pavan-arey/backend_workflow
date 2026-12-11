import logging
logger = logging.getLogger(__name__)

from fastapi.testclient import TestClient
from main import app, tickets

client = TestClient(app)

def test_create_ticket():
    tickets.clear()
    response = client.post(
        "/tickets",
        json = {
            "requester":"dwight",
            "beneficiary":"flenderson",
            "application":"airtable"
        }
    )
    #print(response.json())
    assert response.status_code == 201
    assert response.json()['beneficiary']=="flenderson"
    assert response.json()['urgent']==False
    logger.info("ticket created")
#test_create_ticket()


'''
arrange - set a clean slate
act - call the post api
assert - validate
'''



def test_missing_feilds():
    tickets.clear()

    response = client.post(
        "/tickets",
        json = {
            "requester":"andrea",
            "application":"airtable"
        }
    )

    assert response.status_code == 422
    assert len(tickets)==0
    
    #print(response.json())

#test_missing_feilds()




def test_idempotency():
    tickets.clear()

    response = client.post(
        "/tickets",
            json = {
                "requester":"john",
                "beneficiary":"angela",
                "application":"airtable"
            }
        )
    assert response.status_code == 201
    ticket_id = response.json()["id"]
    
    first = client.post(
        f"/tickets/{ticket_id}",
        json = {"urgency_reason" : "critical access issue"}
    )
    #breakpoint()
    second = client.post(
        f"/tickets/{ticket_id}",
        json = {"urgency_reason":"second escalation"}
    )
    assert first.status_code == 200
    assert second.status_code == 200
    assert second.json()['urgent']==True
    assert second.json()['urgency_reason']=="critical access issue"



def test_ticket_not_found():
    tickets.clear()
    ticket_id = 9999

    response = client.get(
        f"/tickets/{ticket_id}"
    )
    assert response.status_code==404




def test_get_all_tickets():
    tickets.clear()
    ticket_response_1 = client.post(
        "/tickets",
        json = {
            "requester":"dwight",
            "beneficiary":"flenderson",
            "application":"airtable"
        }
    )
    #print(ticket_response_1.json)
    ticket_response_2 = client.post(
        "/tickets",
        json = {
            "requester":"dwight2",
            "beneficiary":"flenderson2",
            "application":"airtable2"
        }
    )
    #print("resp",ticket_response_2.json)

    get_ticket_response = client.get(
        "/tickets"
    )
    #print(get_ticket_response.json())

    assert get_ticket_response.status_code == 200
    assert len(get_ticket_response.json()) == 2

#test_get_all_tickets()




def test_closed_ticket_escalation():
    tickets.clear()

    response = client.post(
        "/tickets",
        json={
            "requester": "dwight",
            "beneficiary": "flenderson",
            "application": "airtable"
        }
    )

    assert response.status_code == 201

    ticket_id = response.json()["id"]
    tickets[ticket_id]["status"] = "Closed"

    response = client.post(
        f"/tickets/{ticket_id}/urgent",
        json={"reason": "Critical access issue"}
    )

    assert response.status_code == 409
    assert response.json()["detail"] == (
        "Cannot escalate a closed ticket"
    )
    assert tickets[ticket_id]["urgent"] is False