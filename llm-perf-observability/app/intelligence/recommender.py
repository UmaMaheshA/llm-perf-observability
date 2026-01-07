RECOMMENDATIONS = {
    "THREAD_POOL_SATURATION": [
        "Increase server thread pool size",
        "Add one more application pod",
        "Tune DB connection pool"
    ],
    "BACKEND_INSTABILITY": [
        "Check downstream dependencies",
        "Enable retries with backoff",
        "Add circuit breakers"
    ],
    "CPU_SATURATION": [
        "Increase CPU limits",
        "Optimize JVM GC",
        "Enable caching"
    ],
    "LOAD_GENERATOR_BOTTLENECK": [
        "Increase JMeter engines",
        "Increase heap on load machines"
    ]
}

def get_recommendations(root_cause):
    return RECOMMENDATIONS.get(root_cause, [])
