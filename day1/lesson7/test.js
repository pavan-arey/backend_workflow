/*
console.log("first output")
setTimeout(()=>{console.log("second output after 200 ms");},200)
console.log("third output")
*/
//promise - js object, which has expected outcomes of an async operation


const request = new Promise((resolve, reject)=>{setTimeout(()=>{resolve("outcome")},200)})
request
    .then(result=>console.log(result))
    .catch(error=>console.log(error))


/*
async function get_results(){
    const result = await request;
    console.log(request)
}
get_results()
*/

/*
const response = await fetch("http://127.0.0.1:8000/tickets")
const data = await response.json()
console.log(data)
*/

