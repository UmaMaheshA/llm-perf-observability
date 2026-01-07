class BottleneckAnalyzer:
    def analyze(self, metrics):
        avg = metrics["avg"]
        p95 = metrics["p95"]
        p99 = metrics["p99"]
        err = metrics["error_pct"]
        tps = metrics["throughput"]

        if p99 > avg * 4 and tps < 300:
            return "THREAD_POOL_SATURATION"

        if err > 1 and p95 > 1500:
            return "BACKEND_INSTABILITY"

        if p95 > 2000 and tps > 800:
            return "CPU_SATURATION"

        if tps < 200 and err < 1:
            return "LOAD_GENERATOR_BOTTLENECK"

        return "SYSTEM_HEALTHY"
