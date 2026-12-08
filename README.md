
# Docker Container Monitoring Dashboard

A web based Docker monitoring application built with Python, Flask, Redis, and Docker. The dashboard tracks running and stopped containers, monitors CPU and memory usage, and stores historical monitoring data using Redis.

## Dashboard Preview

![Docker Container Monitoring Dashboard](screenshots/dashboard.png)

## Overview

The Docker Container Monitoring Dashboard provides a centralized interface for monitoring Docker containers and their resource utilization.

The application communicates with Docker Engine through the Docker SDK for Python, collects container statistics, and exposes the information through Flask REST API endpoints.

Redis stores timestamped historical monitoring snapshots, while a JavaScript frontend automatically refreshes the dashboard every five seconds.

## Features

- **Container Discovery:** Automatically discovers Docker containers, including running and stopped containers.
- **Container Status:** Displays the current status of each container.
- **CPU Monitoring:** Collects and calculates container CPU usage percentages.
- **Memory Monitoring:** Tracks container memory consumption in MiB and percentages.
- **Live Dashboard:** Displays container information through a web-based interface.
- **Automatic Refresh:** Updates monitoring information every five seconds.
- **Historical Metrics:** Stores timestamped container metrics in Redis.
- **Metrics History API:** Retrieves up to 100 historical monitoring snapshots.
- **Redis Health Check:** Verifies Redis connectivity through a Flask API endpoint.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming language |
| Flask 3.1.2 | Web framework and REST API |
| Redis 7 | Historical metrics storage |
| redis-py 6.4.0 | Python Redis client |
| Docker SDK 7.1.0 | Docker Engine communication |
| Docker Compose | Application orchestration |
| HTML5 | Dashboard structure |
| CSS3 | Dashboard styling |
| JavaScript | Dynamic updates and API requests |

## Architecture

The application uses a three layer architecture:

1. **Presentation Layer:** HTML, CSS, and JavaScript display monitoring information.
2. **Application Layer:** Flask and Python collect container information and calculate metrics.
3. **Data and Infrastructure Layer:** Docker Engine provides container statistics, while Redis stores historical snapshots.

### Data Flow

1. The browser requests container information from Flask.
2. Flask uses the Docker SDK to retrieve container information and statistics.
3. Python calculates CPU and memory usage.
4. Flask stores a timestamped snapshot in Redis.
5. Flask returns container information as JSON.
6. JavaScript updates the dashboard.
7. The process repeats every five seconds.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the monitoring dashboard |
| GET | `/api/health` | Checks Redis connectivity |
| GET | `/api/containers` | Returns current container metrics and saves a historical snapshot |
| GET | `/api/metrics/history` | Retrieves historical monitoring snapshots |

## Project Structure

```text
container-monitoring-dashboard/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── docker_monitor.py
│   ├── redis_client.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── dashboard.js
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── run.py
```

## Prerequisites

Before running the application, make sure you have:

- Docker Desktop installed and running.
- Docker Compose available.
- Git installed.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Only1Sadad/Container-Monitoring-Dashboard.git
```

### 2. Navigate into the project directory

```bash
cd Container-Monitoring-Dashboard
```

### 3. Build and start the application

```bash
docker compose up --build -d
```

This starts the Flask application and Redis service.

### 4. Open the dashboard

Visit:

http://localhost:9009/

### 5. Check application health

Visit:

http://localhost:9009/api/health

### 6. View current container metrics

Visit:

http://localhost:9009/api/containers

### 7. View historical metrics

Visit:

http://localhost:9009/api/metrics/history

## Useful Docker Commands

Check running services:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f web
```

View Redis logs:

```bash
docker compose logs -f redis
```

Stop the application:

```bash
docker compose down
```

Rebuild the application:

```bash
docker compose up --build -d
```

## Redis Implementation

Redis is used to store historical monitoring snapshots.

Each snapshot contains:

- A UTC timestamp.
- Container names and image information.
- Container status.
- CPU usage.
- Memory usage.

The application uses Redis list operations:

- `LPUSH` adds new snapshots.
- `LTRIM` retains the latest 100 snapshots.
- `LRANGE` retrieves historical snapshots.

Redis persistence is enabled through a named Docker volume and Append Only File (AOF) configuration.

## Security Considerations

The application mounts the Docker socket to communicate with Docker Engine.

**Important:** Access to the Docker socket provides broad control over Docker. This project is intended for trusted local development. Do not expose the Docker API or monitoring dashboard publicly without appropriate security controls.

## Future Improvements

- Historical CPU and memory charts.
- Eastern Time display for timestamps.
- Historical metrics filtering.
- Individual container detail views.
- CPU and memory threshold alerts.
- Authentication and access control.
- Automated testing.

## Learning Outcomes

This project provided hands-on experience with:

- Python backend development.
- Flask REST API development.
- Docker container management.
- Docker SDK integration.
- Redis data storage.
- CPU and memory monitoring.
- Frontend and backend integration.
- Docker Compose orchestration.
- Infrastructure monitoring concepts.

## Author

**Sadad Yusuf**

- GitHub: [Only1Sadad](https://github.com/Only1Sadad)
- LinkedIn: [Sadad Yusuf](https://www.linkedin.com/in/sadadyusuf/)
