/*async function saveVitals(){

let name=
document.getElementById(
"name"
).value;

let sys=
document.getElementById(
"sys"
).value;

let dia=
document.getElementById(
"dia"
).value;


await fetch(
"/api/vital-update",

{

method:"POST",

headers:{

"Content-Type":
"application/json"

},

body:JSON.stringify({

patient_name:name,
systolic_pressure:sys,
diastolic_pressure:dia

})

}

);


loadDashboard();

loadLogs();

}



async function loadDashboard(){

let response=
await fetch(
"/api/vitals"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

let danger="";


if(

item.systolic_pressure>140 ||

item.diastolic_pressure>90

)

{

danger="high";

}


output+=`

<tr class="${danger}">

<td>${item.patient_name}</td>

<td>${item.systolic_pressure}</td>

<td>${item.diastolic_pressure}</td>

</tr>

`;

});


document.getElementById(
"dashboard"
).innerHTML=output;

}

async function loadLogs(){

let response=
await fetch(
"/api/logs"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

output+=`

<li>

${item.patient_name}

:

${item.systolic_pressure}

/

${item.diastolic_pressure}

</li>

`;

});


document.getElementById(
"logs"
).innerHTML=output;

}


loadDashboard();

loadLogs();*/

/*async function saveVitals(){
    let name = document.getElementById("name").value;
    let sys = document.getElementById("sys").value;
    let dia = document.getElementById("dia").value;

    if(!name || !sys || !dia) {
        alert("Please fill out all fields.");
        return;
    }

    await fetch("/api/vital-update", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            patient_name: name,
            systolic_pressure: parseInt(sys),
            diastolic_pressure: parseInt(dia)
        })
    });

    // Clear input fields after saving
    document.getElementById("name").value = "";
    document.getElementById("sys").value = "";
    document.getElementById("dia").value = "";

    loadDashboard();
    loadLogs();
}

async function loadDashboard(){
    let response = await fetch("/api/vitals");
    let data = await response.json();
    let output = "";

    data.forEach(item => {
        let danger = "";
        if(item.systolic_pressure > 140 || item.diastolic_pressure > 90) {
            danger = "high";
        }

        output += `
        <tr class="${danger}">
            <td>${item.patient_name}</td>
            <td>${item.systolic_pressure}</td>
            <td>${item.diastolic_pressure}</td>
        </tr>
        `;
    });

    document.getElementById("dashboard").innerHTML = output;
}

async function loadLogs(){
    let response = await fetch("/api/logs");
    let data = await response.json();
    let output = "";

    data.forEach(item => {
        output += `
        <li>
            <strong>${item.patient_name}</strong>: ${item.systolic_pressure}/${item.diastolic_pressure} mmHg 
            <small style="color: gray; margin-left: 10px;">(${item.updated_at})</small>
        </li>
        `;
    });

    document.getElementById("logs").innerHTML = output;
}

// Initial fetch on page load
loadDashboard();
loadLogs(); */

// ---------- SAVE VITALS ----------
/*
async function saveVitals() {

    let name = document.getElementById("name").value;
    let sys = document.getElementById("sys").value;
    let dia = document.getElementById("dia").value;

    if (!name || !sys || !dia) {
        alert("Please fill out all fields.");
        return;
    }

    try {
        let response = await fetch("/api/vital-update", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                patient_name: name,
                systolic_pressure: parseInt(sys),
                diastolic_pressure: parseInt(dia)
            })
        });

        let result = await response.json();

        alert(result.message || "Saved successfully!");

        // clear fields
        document.getElementById("name").value = "";
        document.getElementById("sys").value = "";
        document.getElementById("dia").value = "";

        // refresh UI
        loadDashboard();
        loadLogs();

    } catch (error) {
        console.error("Save error:", error);
        alert("Failed to save data!");
    }
}


// ---------- DASHBOARD ----------
async function loadDashboard() {

    try {
        let response = await fetch("/api/vitals");
        let data = await response.json();

        let output = "";

        data.forEach(item => {

            let dangerClass = "";

            if (item.systolic_pressure > 140 || item.diastolic_pressure > 90) {
                dangerClass = "high";
            }

            output += `
            <tr class="${dangerClass}">
                <td>${item.patient_name}</td>
                <td>${item.systolic_pressure}</td>
                <td>${item.diastolic_pressure}</td>
            </tr>
            `;
        });

        document.getElementById("dashboard").innerHTML = output;

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}


// ---------- LAST 10 LOGS ----------
async function loadLogs() {

    try {
        let response = await fetch("/api/logs");
        let data = await response.json();

        let output = "";

        data.forEach(item => {
            output += `
            <tr>
                <td>${item.patient_name}</td>
                <td>${item.systolic_pressure}</td>
                <td>${item.diastolic_pressure}</td>
                <td>${item.updated_at}</td>
            </tr>
            `;
        });

        document.getElementById("logs").innerHTML = output;

    } catch (error) {
        console.error("Logs error:", error);
    }
}


// ---------- INITIAL LOAD ----------
loadDashboard();
loadLogs(); 


// ---------------- SAVE VITALS ----------------
async function saveVitals() {

    let name = document.getElementById("name").value;
    let sys = document.getElementById("sys").value;
    let dia = document.getElementById("dia").value;

    if (!name || !sys || !dia) {
        alert("Please fill out all fields");
        return;
    }

    try {
        let response = await fetch("http://127.0.0.1:5001/api/vital-update", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                patient_name: name,
                systolic_pressure: parseInt(sys),
                diastolic_pressure: parseInt(dia)
            })
        });

        let result = await response.json();
        alert(result.message);

        // clear inputs
        document.getElementById("name").value = "";
        document.getElementById("sys").value = "";
        document.getElementById("dia").value = "";

        // refresh UI
        loadDashboard();
        loadLogs();

    } catch (error) {
        console.error("Save error:", error);
        alert("Error saving data");
    }
}


// ---------------- DASHBOARD ----------------
async function loadDashboard() {

    try {
        let response = await fetch("http://127.0.0.1:5001/api/vitals");
        let data = await response.json();

        let output = "";

        data.forEach(item => {

            let statusClass = "";

            if (item.systolic_pressure > 140 || item.diastolic_pressure > 90) {
                statusClass = "high";
            }

            output += `
                <tr class="${statusClass}">
                    <td>${item.patient_name}</td>
                    <td>${item.systolic_pressure}</td>
                    <td>${item.diastolic_pressure}</td>
                </tr>
            `;
        });

        document.getElementById("dashboard").innerHTML = output;

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}


// ---------------- LAST 10 LOGS ----------------
async function loadLogs() {

    try {
        let response = await fetch("http://127.0.0.1:5001/api/logs");
        let data = await response.json();

        let output = "";

        data.forEach(item => {

            output += `
                <tr>
                    <td>${item.patient_name}</td>
                    <td>${item.systolic_pressure}</td>
                    <td>${item.diastolic_pressure}</td>
                    <td>${item.updated_at}</td>
                </tr>
            `;
        });

        document.getElementById("logs").innerHTML = output;

    } catch (error) {
        console.error("Logs error:", error);
    }
}


// ---------------- AUTO LOAD ON PAGE OPEN ----------------
window.onload = function () {
    loadDashboard();
    loadLogs();
};
*/

// -------- SAVE VITALS --------
/*
async function saveVitals() {

    let name = document.getElementById("name").value;
    let sys = document.getElementById("sys").value;
    let dia = document.getElementById("dia").value;

    let res = await fetch("/api/vital-update", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            patient_name: name,
            systolic_pressure: parseInt(sys),
            diastolic_pressure: parseInt(dia)
        })
    });

    let data = await res.json();
    alert(data.message);

    loadDashboard();
    loadLogs();
}


// -------- DASHBOARD --------
async function loadDashboard() {

    let res = await fetch("/api/vitals");
    let data = await res.json();

    let output = "";

    data.forEach(item => {
        output += `
        <tr>
            <td>${item.patient_name}</td>
            <td>${item.systolic_pressure}</td>
            <td>${item.diastolic_pressure}</td>
        </tr>
        `;
    });

    document.getElementById("dashboard").innerHTML = output;
}


// -------- LOGS --------
async function loadLogs() {

    try {
        let response = await fetch("/api/logs");
        let data = await response.json();

        console.log("LOGS:", data); // DEBUG LINE

        let output = "";

        if (data.length === 0) {
            output = `<tr><td colspan="4">No data found</td></tr>`;
        }

        data.forEach(item => {
            output += `
                <tr>
                    <td>${item.patient_name}</td>
                    <td>${item.systolic_pressure}</td>
                    <td>${item.diastolic_pressure}</td>
                    <td>${item.updated_at}</td>
                </tr>
            `;
        });

        document.getElementById("logs").innerHTML = output;

    } catch (error) {
        console.error("Logs error:", error);
    }
}


// -------- AUTO LOAD --------
loadDashboard();
loadLogs();  */
/* 
async function saveVitals() {

    let name = document.getElementById("name").value;
    let sys = document.getElementById("sys").value;
    let dia = document.getElementById("dia").value;

    let res = await fetch("/api/vital-update", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            patient_name: name,
            systolic_pressure: parseInt(sys),
            diastolic_pressure: parseInt(dia)
        })
    });

    let data = await res.json();
    alert(data.message);

    loadDashboard();
    loadLogs();
}


async function loadDashboard() {

    let res = await fetch("/api/vitals");
    let data = await res.json();

    let output = "";

    data.forEach(item => {
        output += `
        <tr>
            <td>${item.patient_name}</td>
            <td>${item.systolic_pressure}</td>
            <td>${item.diastolic_pressure}</td>
        </tr>`;
    });

    document.getElementById("dashboard").innerHTML = output;
}


async function loadLogs() {

    let res = await fetch("/api/logs");
    let data = await res.json();

    let output = "";

    if (data.length === 0) {
        output = `<tr><td colspan="4">No logs found</td></tr>`;
    }

    data.forEach(item => {
        output += `
        <tr>
            <td>${item.patient_name}</td>
            <td>${item.systolic_pressure}</td>
            <td>${item.diastolic_pressure}</td>
            <td>${item.updated_at}</td>
        </tr>`;
    });

    document.getElementById("logs").innerHTML = output;
}


window.onload = function () {
    loadDashboard();
    loadLogs();
};
*/
/* async function saveVitals() {

    let name = document.getElementById("name").value;
    let sys = document.getElementById("sys").value;
    let dia = document.getElementById("dia").value;

    if (!name || !sys || !dia) {
        alert("Please fill all fields");
        return;
    }

    let res = await fetch("http://127.0.0.1:5001/api/vital-update", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            patient_name: name,
            systolic_pressure: Number(sys),
            diastolic_pressure: Number(dia)
        })
    });

    let data = await res.json();
    alert(data.message);

    loadDashboard();
    loadLogs();
}


async function loadDashboard() {

    let res = await fetch("http://127.0.0.1:5001/api/vitals");
    let data = await res.json();

    let output = "";

    data.forEach(item => {
        output += `
        <tr>
            <td>${item.patient_name}</td>
            <td>${item.systolic_pressure}</td>
            <td>${item.diastolic_pressure}</td>
        </tr>`;
    });

    document.getElementById("dashboard").innerHTML = output;
}


async function loadLogs() {

    let res = await fetch("http://127.0.0.1:5001/api/logs");
    let data = await res.json();

    let output = "";

    if (!data || data.length === 0) {
        output = `<tr><td colspan="4">No logs found</td></tr>`;
    } else {
        data.forEach(item => {
            output += `
            <tr>
                <td>${item.patient_name}</td>
                <td>${item.systolic_pressure}</td>
                <td>${item.diastolic_pressure}</td>
                <td>${item.updated_at}</td>
            </tr>`;
        });
    }

    document.getElementById("logs").innerHTML = output;
}


window.onload = function () {
    loadDashboard();
    loadLogs();
}; */
/*async function saveVitals(){

let name=
document.getElementById(
"name"
).value;

let sys=
document.getElementById(
"sys"
).value;

let dia=
document.getElementById(
"dia"
).value;


await fetch(
"/api/vital-update",

{

method:"POST",

headers:{

"Content-Type":
"application/json"

},

body:JSON.stringify({

patient_name:name,
systolic_pressure:sys,
diastolic_pressure:dia

})

}

);


loadDashboard();

loadLogs();

}



async function loadDashboard(){

let response=
await fetch(
"/api/vitals"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

let danger = "";
// This logic matches your assignment requirement 
if (item.systolic_pressure > 140 || item.diastolic_pressure > 90) {
    danger = "high";
}


output+=`

<tr class="${danger}">

<td>${item.patient_name}</td>

<td>${item.systolic_pressure}</td>

<td>${item.diastolic_pressure}</td>

</tr>

`;

});


document.getElementById(
"dashboard"
).innerHTML=output;

}



async function loadLogs(){

let response=
await fetch(
"/api/logs"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

output+=`

<li>

${item.patient_name}

:

${item.systolic_pressure}

/

${item.diastolic_pressure}

</li>

`;

});


document.getElementById(
"logs"
).innerHTML=output;

}


loadDashboard();

loadLogs();*/
 
/*async function saveVitals(){

let name =
document.getElementById("name").value.trim();

let sys =
document.getElementById("sys").value.trim();

let dia =
document.getElementById("dia").value.trim();


// Name validation

let pattern = /^[A-Za-z ]+$/;

if(!pattern.test(name))
{
alert("Name should contain only letters");
return;
}


// Integer validation

if(
!Number.isInteger(Number(sys))
||
!Number.isInteger(Number(dia))
)
{
alert("Systolic and Diastolic must be integer");
return;
}


// Send data

await fetch(
"/api/vital-update",

{

method:"POST",

headers:{

"Content-Type":
"application/json"

},

body:JSON.stringify({

patient_name:name,

systolic_pressure:
parseInt(sys),

diastolic_pressure:
parseInt(dia)

})

}

);


// Clear input box

document.getElementById(
"name"
).value="";

document.getElementById(
"sys"
).value="";

document.getElementById(
"dia"
).value="";



loadDashboard();

loadLogs();

}




async function loadDashboard(){

let response=
await fetch(
"/api/vitals"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

let danger="";

if(
item.systolic_pressure>140
||
item.diastolic_pressure>90
)
{
danger="high";
}


output+=`

<tr class="${danger}">

<td>${item.patient_name}</td>

<td>${item.systolic_pressure}</td>

<td>${item.diastolic_pressure}</td>

<td>${item.updated_at}</td>

</tr>

`;

});


document.getElementById(
"dashboard"
).innerHTML=output;

}




async function loadLogs(){

let response=
await fetch(
"/api/logs"
);

let data=
await response.json();

let output="";


data.forEach(item=>{

output+=`

<li>

${item.patient_name}

:

${item.systolic_pressure}

/

${item.diastolic_pressure}

(${item.updated_at})

</li>

`;

});


document.getElementById(
"logs"
).innerHTML=output;

}



loadDashboard();

loadLogs();*/



async function saveVitals(){

    let name = document.getElementById("name").value.trim();
    let sys = document.getElementById("sys").value.trim();
    let dia = document.getElementById("dia").value.trim();

    // ---------- VALIDATION ----------
    let pattern = /^[A-Za-z ]+$/;

    // if(!pattern.test(name)){
    //     alert("Name should contain only letters");
    //     return;
    // }

    // if(
    //     !Number.isInteger(Number(sys)) ||
    //     !Number.isInteger(Number(dia))
    // ){
    //     alert("Systolic and Diastolic must be integers");
    //     return;
    // }

    // ---------- SEND DATA ----------
    await fetch("/api/vital-update", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            patient_name: name,
            systolic_pressure: parseInt(sys),
            diastolic_pressure: parseInt(dia)
        })
    });

    // ---------- CLEAR INPUT ----------
    document.getElementById("name").value = "";
    document.getElementById("sys").value = "";
    document.getElementById("dia").value = "";

    // ---------- RELOAD DATA ----------
    loadDashboard();
    loadLogs();
}


// ================= DASHBOARD (ONLY 1 DATA) =================
async function loadDashboard(){

    let response = await fetch("/api/dashboard");
    let data = await response.json();

    let output = "";

    if(data.patient_name){

        output = `
        <tr>
            <td>${data.patient_name}</td>
            <td>${data.systolic_pressure}</td>
            <td>${data.diastolic_pressure}</td>
            <td>${data.updated_at}</td>
        </tr>
        `;
    }

    document.getElementById("dashboard").innerHTML = output;
}


// ================= LOGS (LAST 20) =================
async function loadLogs(){

    let response = await fetch("/api/logs");
    let data = await response.json();

    let output = "";

    data.forEach(item => {

        output += `
        <tr>
            <td>${item.patient_name}</td>
            <td>${item.systolic_pressure}</td>
            <td>${item.diastolic_pressure}</td>
            <td>${item.updated_at}</td>
        </tr>
        `;
    });

    document.getElementById("logs").innerHTML = output;
}


// ---------- AUTO LOAD ----------
window.onload = function(){
    loadDashboard();
    loadLogs();
};