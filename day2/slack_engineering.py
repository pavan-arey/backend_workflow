'''
webhook - user giving response/input for backedn to process, instead we checking from ythr backend again and agiain


Event-driven architecture is a design approach where components respond to events instead of relying entirely on sequential or scheduled processing.

Webhooks are a mechanism (a single HTTP POST callback), while event-driven architecture (EDA) is a broader design paradigm




6. The three-second acknowledgement requirement

Slack expects interactive requests to be acknowledged within three seconds. Bolt exposes the ack() function for this purpose.




'''



body = {
    "user": {
        "id": "U98765"
    },
    "channel": {
        "id": "C12345"
    },
    "actions": [
        {
            "action_id": "mark_urgent",
            "value": "ITSD-152153"
        }
    ]
}


print(body['user']['id'])
print(body['channel']['id'])
print(body['actions'][0]['value'])
print(body['actions'][0]['action_id'])

