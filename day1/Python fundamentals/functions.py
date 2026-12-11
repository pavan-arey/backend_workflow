#performs specific task, and can be reused
'''
def create_ticket(id, name, beneficiary, application, status, urgency):
    ticket = {
        'id': id,
        'username':name,
        'beneficiary': beneficiary,
        'application':application,
        'status':status,
        'urgency':urgency
    }
    print(ticket)
    return ticket

create_ticket(12, 'sd','fg','df','e',False)

'''


#What happens if the beneficiary is missing?
def create_ticket(id, name, beneficiary, application, status, urgency):
    if not beneficiary:
        return ValueError("beneficiary is needed")
    ticket = {
        'id': id,
        'username':name,
        'beneficiary': beneficiary,
        'application':application,
        'status':status,
        'urgency':urgency
    }
    return ticket



#Exceptions allow your program to handle failures.
'''
try:
    create_ticket('id',"")
except ValueError as Error:
    print(Error)

'''



