# app/intelligence/anomaly_detector.py

from typing import Dict

class AnomalyDetector:
    """
    Detects anomalies in performance metrics by comparing
    current run metrics with historical baseline.
    """

    def detect(self, baseline: Dict, current: Dict) -> Dict:
        """
        baseline & current should contain:
        avg, p95, p99, error_pct, throughput
        """

        anomalies = {}

        anomalies["p95_latency"] = self._check_spike(
            baseline["p95"], current["p95"], 0.30
        )

        anomalies["p99_latency"] = self._check_spike(
            baseline["p99"], current["p99"], 0.30
        )

        anomalies["error_rate"] = self._check_spike(
            baseline["error_pct"], current["error_pct"], 0.20
        )

        anomalies["throughput"] = self._check_drop(
            baseline["throughput"], current["throughput"], 0.25
        )

        anomalies["status"] = "anomalous" if any(
            v in ["spike", "drop"] for v in anomalies.values()
        ) else "normal"

        return anomalies

    def _check_spike(self, base, curr, threshold):
        base = float(base)
        curr = float(curr)
        if curr > base * (1 + threshold):
            return "spike"
        return "normal"

    def _check_drop(self, base, curr, threshold):
        base = float(base)
        curr = float(curr)
        if curr < base * (1 - threshold):
            return "drop"
        return "normal"
