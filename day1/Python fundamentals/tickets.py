# create a function to mark an existing ticket as urgent

'''
ticket = {
    "id": "ITSD-1001",
    "requester": "Andrea",
    "beneficiary": "Contractor",
    "status": "Open",
    "urgent": False
}

'''
'''
def mark_as_urgent(ticket, reason):
    if not ticket:
        raise ValueError('ticket is missing')
    if not reason:
        raise ValueError('reason is missing')
    ticket['urgent']=True
    ticket['urgency_reason']=reason
    return ticket


result = mark_as_urgent(
    ticket,
    "Employee cannot access a critical application"
)

print(result)

'''




ticket = {
    "id": "ITSD-1001",
    "status": "Open",
    "urgent": False
}


def mark_as_urgent(ticket, reason):
    if ticket['urgent'] is not True:
        ticket['urgent'] = True
        ticket['urgency_reason']=reason
    return ticket

mark_as_urgent(ticket, "Cannot access Airtable")
mark_as_urgent(ticket, "Second escalation attempt")

print(ticket)
