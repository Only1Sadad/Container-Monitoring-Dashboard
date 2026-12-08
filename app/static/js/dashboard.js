/**
 * Updates the dashboard data.
 * This function is responsible for refreshing or modifying the data displayed
 * on the dashboard to ensure it reflects the latest information.
 */


async function loadContainers() {
    try {
        // Request container data from Flask
        const response = await fetch("/api/containers");

        // Convert the response into JavaScript data
        const containers = await response.json();

        // Update summary cards
        const total = containers.length;

        const running = containers.filter(
            container => container.status === "running"
        ).length;

        const stopped = total - running;

        document.getElementById("total-containers").textContent = total;
        document.getElementById("running-containers").textContent = running;
        document.getElementById("stopped-containers").textContent = stopped;

        // Get the table body
        const tableBody = document.getElementById("container-table-body");

        // Clear existing rows
        tableBody.replaceChildren();

        // Create a row for each container
        containers.forEach(container => {
            const row = document.createElement("tr");

            const values = [
                container.name,
                container.image,
                container.status,
                container.cpu_percent !== null
                    ? `${container.cpu_percent}%`
                    : "N/A",
                container.memory_usage_mb !== null
                    ? `${container.memory_usage_mb} MiB`
                    : "N/A"
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            tableBody.appendChild(row);
        });

    } catch (error) {
        console.error("Error loading containers:", error);
    }
}

// Load container data when the page opens
loadContainers();

// Refresh container data every 5 seconds
setInterval(loadContainers, 5000);
