from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()

tickets = {
    1001: {
        "requester": "Andrea",
        "beneficiary": "Contractor",
        "application": "Airtable",
        "status": "Open",
        "urgent": False
    },
    1002: {
        "requester": "John",
        "beneficiary": "John",
        "application": "Slack",
        "status": "Open",
        "urgent": False
    }
}

@app.get("/")

def home():
    return {"status":"ok"}






class Ticketcreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    requester: str = Field(min_length=1)
    beneficiary: str = Field(min_length=1)
    application: str = Field(min_length=1)
    

@app.post("/tickets", status_code = 201)
def ticket_create(data:Ticketcreate):
    ticket_id = len(tickets)+1001
    ticket = {
        "id":ticket_id,
        "status":"open",
        "urgent":False,
        **data.model_dump()
    }
    tickets[ticket_id] = ticket
    return ticket



@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id:int):
    if ticket_id not in tickets:
        raise HTTPException(
            status_code = 404,
            detail = "Ticket Not found"
        )
    return tickets[ticket_id]


class UrgencyRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    urgency_reason : str = Field(min_length=1)

@app.post("/tickets/{ticket_id}")
def mark_as_urgent(ticket_id:int, data: UrgencyRequest):
    if tickets[ticket_id]['status']=="closed":
        raise HTTPException(
            status_code=409,
            detail= "cannot escalate a closed ticket"
        )
    if tickets[ticket_id]['urgent'] is not True:
        tickets[ticket_id]['urgency_reason'] = data.urgency_reason
        tickets[ticket_id]['urgent'] = True
    return tickets[ticket_id]




@app.get("/tickets")
def get_all_tickets():
    ticketlist = list()
    for id, ticket in tickets.items():
        ticketlist.append({**ticket, "id": id})
    return ticketlist