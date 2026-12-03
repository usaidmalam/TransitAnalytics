let routeData = [];
let routeChart = null;
let historyChart = null;

// Retrieve data from the backend API
async function fetchData(endpoint) {
    const response = await fetch(endpoint);

    if (!response.ok) {
        throw new Error(`HTTP error: ${response.status}`);
    }

    return await response.json();
}

// Format delay values in minutes
function formatDelay(value) {
    if (value === null || value === undefined) {
        return "N/A";
    }

    return Number(value).toFixed(2) + " min";
}

// Load the overview statistics
async function loadSummary() {
    const data = await fetchData("/api/summary");

    document.getElementById("total-records").textContent =
        Number(data.total_records).toLocaleString();

    document.getElementById("total-routes").textContent =
        data.total_routes;

    document.getElementById("average-delay").textContent =
        formatDelay(data.average_delay);

    document.getElementById("last-updated").textContent =
        data.last_updated
            ? new Date(data.last_updated).toLocaleString()
            : "N/A";
}

// Display route statistics in the table
function renderTable(search = "") {
    const table = document.getElementById("route-table");

    table.replaceChildren();

    const filtered = routeData.filter(route =>
        String(route.route_id).toLowerCase().includes(
            search.toLowerCase()
        )
    );

    for (const route of filtered) {
        const row = document.createElement("tr");

        const values = [
            route.route_id,
            Number(route.total_records).toLocaleString(),
            formatDelay(route.average_delay),
            formatDelay(
                route.maximum_delay == null
                    ? null
                    : Number(route.maximum_delay) / 60
            )
        ];

        for (const value of values) {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        }

        table.appendChild(row);
    }

    if (filtered.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 4;
        cell.textContent = "No matching routes";

        row.appendChild(cell);
        table.appendChild(row);
    }
}

// Load route statistics and comparison chart
async function loadRoutes() {
    routeData = await fetchData("/api/routes");

    renderTable(
        document.getElementById("route-search").value
    );

    const topRoutes = routeData.slice(0, 10);

    if (routeChart) {
        routeChart.destroy();
    }

    routeChart = new Chart(
        document.getElementById("route-chart"),
        {
            type: "bar",
            data: {
                labels: topRoutes.map(
                    route => "Route " + route.route_id
                ),
                datasets: [{
                    label: "Average reported delay (minutes)",
                    data: topRoutes.map(
                        route => Number(route.average_delay)
                    ),
                    backgroundColor: "#0879ba",
                    borderRadius: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        }
    );
}

// Load historical delay data
async function loadHistory() {
    const hours =
        document.getElementById("history-hours").value;

    const data = await fetchData(
        `/api/history?hours=${hours}`
    );

    if (historyChart) {
        historyChart.destroy();
    }

    historyChart = new Chart(
        document.getElementById("history-chart"),
        {
            type: "line",
            data: {
                labels: data.map(record =>
                    new Date(record.hour).toLocaleString()
                ),
                datasets: [{
                    label: "Average reported delay (minutes)",
                    data: data.map(
                        record => Number(record.average_delay)
                    ),
                    borderColor: "#7858a5",
                    backgroundColor: "rgba(120, 88, 165, 0.1)",
                    fill: true,
                    tension: 0.3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false
            }
        }
    );
}

// Update the connection status
function setStatus(message, color) {
    const status = document.getElementById("status");

    status.textContent = message;
    status.style.backgroundColor = color;
}

// Refresh all dashboard data
async function refreshDashboard() {
    try {
        await Promise.all([
            loadSummary(),
            loadRoutes(),
            loadHistory()
        ]);

        setStatus("API Connected", "#087344");

    } catch (error) {
        console.error(error);

        setStatus("Unable to load data", "#991b1b");
    }
}

// Handle route search
document.getElementById("route-search")
    .addEventListener("input", event => {
        renderTable(event.target.value);
    });

// Handle history time range changes
document.getElementById("history-hours")
    .addEventListener("change", () => {
        loadHistory().catch(error => {
            console.error(error);
            setStatus("Unable to load history", "#991b1b");
        });
    });

// Load dashboard when the page opens
refreshDashboard();

// Refresh the dashboard every minute
setInterval(refreshDashboard, 60000);