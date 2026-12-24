const API_URL = "http://127.0.0.1:8000/incidents";

let allIncidents = [];


// LOAD INCIDENTS

async function loadIncidents() {

    try {

        const response = await fetch(`${API_URL}?limit=100`);

        if (!response.ok) {
            throw new Error("Failed to fetch incidents");
        }

        const data = await response.json();

        allIncidents = data.incidents;

        updateSummary();

        filterIncidents();

    } catch (error) {

        console.error("Error:", error);

    }

}


// UPDATE SUMMARY

function updateSummary() {

    const total = allIncidents.length;

    const open = allIncidents.filter(
        incident => incident.status === "OPEN"
    ).length;

    const critical = allIncidents.filter(
        incident => incident.severity === "CRITICAL"
    ).length;


    document.getElementById("total-incidents").textContent = total;

    document.getElementById("open-incidents").textContent = open;

    document.getElementById("critical-incidents").textContent = critical;

}


// DISPLAY INCIDENTS

function displayIncidents(incidents) {

    const tableBody = document.getElementById("incident-table-body");

    tableBody.innerHTML = "";


    if (incidents.length === 0) {

        const row = document.createElement("tr");

        const cell = document.createElement("td");

        cell.colSpan = 7;

        cell.textContent = "No matching incidents found.";

        row.appendChild(cell);

        tableBody.appendChild(row);

        return;

    }


    incidents.forEach(incident => {

        const row = document.createElement("tr");


        function createCell(value) {

            const cell = document.createElement("td");

            cell.textContent = value;

            row.appendChild(cell);

        }


        // Incident ID
createCell(incident.incident_id);

// Rule Name
createCell(incident.rule_name);

// Severity Badge
const severityCell = document.createElement("td");

const severityBadge = document.createElement("span");

severityBadge.textContent = incident.severity;

severityBadge.className =
    "severity-badge severity-" +
    incident.severity.toLowerCase();

severityCell.appendChild(severityBadge);

row.appendChild(severityCell);


// Status Badge
const statusCellDisplay = document.createElement("td");

const statusBadge = document.createElement("span");

statusBadge.textContent = incident.status;

statusBadge.className =
    "status-badge status-" +
    incident.status.toLowerCase();

statusCellDisplay.appendChild(statusBadge);

row.appendChild(statusCellDisplay);


        // STATUS UPDATE COLUMN

        const statusCell = document.createElement("td");

        const statusSelect = document.createElement("select");

        statusSelect.className = "action-select";

        const statuses = [
            "OPEN",
            "IN_PROGRESS",
            "RESOLVED",
            "CLOSED"
        ];

        statuses.forEach(status => {

            const option = document.createElement("option");

            option.value = status;

            option.textContent = status;

            if (status === incident.status) {
                option.selected = true;
            }

            statusSelect.appendChild(option);

        });


        const statusButton = document.createElement("button");

        statusButton.textContent = "Update";

        statusButton.className = "action-button";

        statusButton.addEventListener("click", () => {

            updateStatus(
                incident.incident_id,
                statusSelect.value
            );

        });


        statusCell.appendChild(statusSelect);

        statusCell.appendChild(statusButton);

        row.appendChild(statusCell);


        // ASSIGNMENT COLUMN

        createCell(incident.assigned_to || "Unassigned");


        const assignCell = document.createElement("td");

        const assignInput = document.createElement("input");

        assignInput.type = "text";

        assignInput.placeholder = "Enter name";

        assignInput.className = "assign-input";


        const assignButton = document.createElement("button");

        assignButton.textContent = "Assign";

        assignButton.className = "action-button";

        assignButton.addEventListener("click", () => {

            assignIncident(
                incident.incident_id,
                assignInput.value
            );

        });


        assignCell.appendChild(assignInput);

        assignCell.appendChild(assignButton);

        row.appendChild(assignCell);


        tableBody.appendChild(row);

    });

}


// SEARCH AND FILTER

function filterIncidents() {

    const searchValue = document
        .getElementById("search-input")
        .value.toLowerCase();

    const severityValue = document
        .getElementById("severity-filter")
        .value;

    const statusValue = document
        .getElementById("status-filter")
        .value;


    const filteredIncidents = allIncidents.filter(incident => {

        const matchesSearch =

            (incident.incident_id || "").toLowerCase().includes(searchValue) ||

            (incident.rule_name || "").toLowerCase().includes(searchValue) ||

            (incident.assigned_to || "").toLowerCase().includes(searchValue);


        const matchesSeverity =

            severityValue === "" ||

            incident.severity === severityValue;


        const matchesStatus =

            statusValue === "" ||

            incident.status === statusValue;


        return matchesSearch && matchesSeverity && matchesStatus;

    });


    displayIncidents(filteredIncidents);

}


// UPDATE INCIDENT STATUS

async function updateStatus(incidentId, newStatus) {

    try {

        const response = await fetch(
            `${API_URL}/${encodeURIComponent(incidentId)}/status`,
            {
                method: "PUT",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    status: newStatus
                })
            }
        );


        if (!response.ok) {
            throw new Error("Failed to update status");
        }


        showMessage("Incident status updated successfully.");

        await loadIncidents();

    } catch (error) {

        showMessage(error.message);

        console.error(error);

    }

}


// ASSIGN INCIDENT

async function assignIncident(incidentId, assignedTo) {

    if (!assignedTo.trim()) {

        showMessage("Please enter an assignee name.");

        return;

    }


    try {

        const response = await fetch(
            `${API_URL}/${encodeURIComponent(incidentId)}/assign`,
            {
                method: "PUT",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    assigned_to: assignedTo.trim()
                })
            }
        );


        if (!response.ok) {
            throw new Error("Failed to assign incident");
        }


        showMessage("Incident assigned successfully.");

        await loadIncidents();

    } catch (error) {

        showMessage(error.message);

        console.error(error);

    }

}


// DISPLAY MESSAGES

function showMessage(message) {

   function showMessage(message, type = "success") {

    const messageElement = document.getElementById("message");

    messageElement.textContent = message;

    messageElement.className = type;

    }

}


// EVENT LISTENERS

document
    .getElementById("search-input")
    .addEventListener("input", filterIncidents);


document
    .getElementById("severity-filter")
    .addEventListener("change", filterIncidents);


document
    .getElementById("status-filter")
    .addEventListener("change", filterIncidents);


// START APPLICATION

loadIncidents();