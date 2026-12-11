/*
async function get_all_tickets() {
const response = await fetch("/tickets")
const tickets = await response.json();
return tickets;
}
await get_all_tickets()







async function create_ticket() {
const response = await fetch(
    "/tickets", {
        method:'POST',
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            requester: "Dwight",
            beneficiary: "Toby",
            application: "Airtable"
        })
    }
)
const ticket = await response.json()
return ticket
}
console.log(await create_ticket())












async function create_ticket(requester, beneficiary, application) {
    const response = await fetch (
        "/tickets",
        {
            "method":"POST",
            "headers":{
                "Content-type":"application/json"
            },
            "body":JSON.stringify({
                requester,
                beneficiary,
                application
            })
        }
    )
    const ticket = await response.json()
    return ticket
}
console.log(await create_ticket("jim","mike","slack"))






async function escalateTicket(ticketId, reason) {
    const response = await fetch(`/tickets/${ticketId}`,{
        "method":"post",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({urgency_reason:reason})

    })
    console.log(await response.json())
}
console.log(await escalateTicket(1001, "time up"))








async function escalateTicket(ticketId, reason) {
    const response = await fetch(`/tickets/${ticketId}`,{
        "method":"post",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({urgency_reason:reason})
    })
    if (!response.ok){
        throw new Error(`HTTP Error: ${response.status}`)
    }
    return await response.json()
}
console.log(await escalateTicket(1001, "time up"))
*/
