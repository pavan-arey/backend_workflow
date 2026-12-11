//console.log("this is a print statement")
/*
PYTHON - JAVASCRIPT

print console.log
True true
False false
none null
Dictionary Object
List Array
def function
elif else if 
not !
and &&
or \|\|
raise throw
except catch
len(tickets) tickets.length
list.append() array.push()
json.dumps JSON.stringify()
json.loads JSON.parse()
*/



/*
const name = 'pavan'
let time = 'ist'
time = 'ust'
console.log(time)
*/


/*
let ticket = {
    id:10,
    requester:"alice",
    aplication:"airtable",
    urgent:false
}
//console.log("ticket urgency: ",ticket.urgent)

ticket.urgent = true
ticket.urgency_reason = "approaching deadline"

//console.log(ticket)
*/


let tickets = [];
tickets.push("1001");
tickets.push("1002");

//console.log(tickets);

/*
if (ticket.urgent == true) console.log("urgent");
else (console.log("not urgent"))
*/



function add(a,b){console.log(a+b)};
//add(3,5)


const adding = (a,b) => a+b
//console.log(adding(34,5))



const ticketsnew = [
    { id: 1001, urgent: true },
    { id: 1002, urgent: false },
    { id: 1003, urgent: true }
];

//for (const ticketids of ticketsnew) {console.log(ticketids.id)}


const urgent = ticketsnew.filter(ticket=>ticket.urgent)
//console.log(urgent)


const ids = ticketsnew.map(tids => tids.id)
//console.log(ids)



const matchingticket = ticketsnew.find(tick => tick.id === 1002)
//console.log(matchingticket)


/*
try{
    throw new Error("invalid ticket");
}
catch (error){console.log(error.message)}

*/






const ticket = {
    id: 1001,
    requester: "Dwight",
    beneficiary: "Toby",
    status: "open",
    urgent: false
};

function markAsUrgent(ticket, reason) {
    if (!ticket) throw new Error("invalid ticket")
    if (!reason) throw new Error("no urgency reason")
    if (ticket.status !== "open") throw new Error ("cannot escalate closed tickets") 
    if (ticket.urgent == false) {
        ticket['urgent'] = true,
        ticket['urgency_reason'] = reason
        return ticket
    }
}

markAsUrgent(ticket, "Cannot access Airtable");

markAsUrgent(ticket, "Second request");

console.assert(ticket.urgent == true)
console.assert(ticket.urgency_reason === "Cannot access Airtable")

//console.log(ticket);





const resolvedTickets = [
    {
        id: 1001,
        source: "Email",
        confirmed: true
    },
    {
        id: 1002,
        source: "Slack",
        confirmed: true
    },
    {
        id: 1003,
        source: "Portal",
        confirmed: false
    },
    {
        id: 1004,
        source: "Portal",
        confirmed: true
    }
];


const closedtickets = resolvedTickets.filter(tickets => tickets.source!="Slack" && tickets.confirmed == true).map(t=>t.id)
console.log(closedtickets)
