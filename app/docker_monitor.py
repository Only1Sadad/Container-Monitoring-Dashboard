
"""
This module is responsible for collecting Docker container information.
"""

import docker  # type: ignore

# Automatically reads the Docker connection configuration
# from the environment and connects to the Docker daemon.
docker_client = docker.from_env()


def calculate_cpu_percent(stats):
    """
    Calculate container CPU utilization percentage.
    """

    cpu_stats = stats.get("cpu_stats", {})
    precpu_stats = stats.get("precpu_stats", {})

    cpu_usage = cpu_stats.get("cpu_usage", {})
    precpu_usage = precpu_stats.get("cpu_usage", {})

    cpu_delta = (
        cpu_usage.get("total_usage", 0)
        - precpu_usage.get("total_usage", 0)
    )

    system_delta = (
        cpu_stats.get("system_cpu_usage", 0)
        - precpu_stats.get("system_cpu_usage", 0)
    )

    online_cpus = cpu_stats.get("online_cpus")

    if not online_cpus:
        online_cpus = len(
            cpu_usage.get("percpu_usage", [])
        )

    if system_delta > 0 and cpu_delta >= 0 and online_cpus > 0:
        cpu_percent = (
            (cpu_delta / system_delta)
            * online_cpus
            * 100.0
        )
        return round(cpu_percent, 2)

    return None


def calculate_memory_usage(stats):
    """
    Calculate container memory usage and percentage.
    """

    memory_stats = stats.get("memory_stats", {})

    memory_used = memory_stats.get("usage", 0)
    memory_limit = memory_stats.get("limit", 0)

    memory_details = memory_stats.get("stats", {})

    # Account for inactive file cache where available.
    cache = memory_details.get(
        "inactive_file",
        memory_details.get(
            "total_inactive_file",
            memory_details.get("cache", 0)
        )
    )

    # Exclude reclaimable cache from displayed usage.
    memory_used = max(memory_used - cache, 0)

    # Convert bytes into MiB.
    memory_used_mb = memory_used / (1024 * 1024)
    memory_limit_mb = memory_limit / (1024 * 1024)

    if memory_limit > 0:
        memory_percent = (memory_used / memory_limit) * 100
    else:
        memory_percent = None

    return {
        "memory_usage_mb": round(memory_used_mb, 2),
        "memory_limit_mb": round(memory_limit_mb, 2),
        "memory_percent": (
            round(memory_percent, 2)
            if memory_percent is not None
            else None
        )
    }


def get_container_info():
    """
    Retrieve Docker container information and resource metrics.

    Returns:
        list: A list of dictionaries containing container information.
    """

    containers = docker_client.containers.list(all=True)

    results = []

    for container in containers:

        cpu_percent = None

        memory_info = {
            "memory_usage_mb": None,
            "memory_limit_mb": None,
            "memory_percent": None
        }

        metrics_error = None

        # Collect resource statistics only for running containers.
        if container.status == "running":
            try:
                stats = container.stats(stream=False)

                cpu_percent = calculate_cpu_percent(stats)

                memory_info = calculate_memory_usage(stats)

            except docker.errors.APIError as error:
                metrics_error = str(error)

        results.append({
            "id": container.short_id,
            "name": container.name,
            "status": container.status,
            "image": container.attrs.get("Config", {}).get(
                "Image", "unknown"
            ),
            "cpu_percent": cpu_percent,
            **memory_info,
            "metrics_error": metrics_error
        })

    return results