from dataclasses import dataclass
import numpy as np
import pandas as pd

from aqi_suite.domain.schema import AQIDataset


@dataclass
class AnalysisSummary:
    count: int
    mean_aqi: float
    median_aqi: float
    p95_aqi: float
    max_aqi: float
    anomaly_count: int


class AQIAnalysisEngine:
    def __init__(self, z_threshold: float = 2.5) -> None:
        self.z_threshold = z_threshold

    def clean(self, dataset: AQIDataset) -> pd.DataFrame:
        frame = dataset.frame.copy()
        frame["timestamp"] = pd.to_datetime(frame["timestamp"], utc=True, errors="coerce")
        for col in ("pm25", "pm10", "aqi"):
            frame[col] = pd.to_numeric(frame[col], errors="coerce")
        frame = frame.dropna(subset=["timestamp", "aqi"]).sort_values("timestamp")
        frame["aqi_interp"] = frame["aqi"].interpolate(method="linear").ffill().bfill()
        return frame.reset_index(drop=True)

    def detect_anomalies(self, frame: pd.DataFrame) -> pd.Series:
        values = frame["aqi_interp"].to_numpy(dtype=float)
        if values.size < 2:
            return pd.Series([False] * len(frame), index=frame.index)
        mean = float(np.mean(values))
        std = float(np.std(values))
        if std == 0.0:
            return pd.Series([False] * len(frame), index=frame.index)
        z_scores = np.abs((values - mean) / std)
        return pd.Series(z_scores >= self.z_threshold, index=frame.index)

    def summarize(self, dataset: AQIDataset) -> tuple[pd.DataFrame, AnalysisSummary]:
        cleaned = self.clean(dataset)
        anomalies = self.detect_anomalies(cleaned)
        cleaned["is_anomaly"] = anomalies
        values = cleaned["aqi_interp"].to_numpy(dtype=float)
        summary = AnalysisSummary(
            count=int(values.size),
            mean_aqi=float(np.mean(values)) if values.size else 0.0,
            median_aqi=float(np.median(values)) if values.size else 0.0,
            p95_aqi=float(np.percentile(values, 95)) if values.size else 0.0,
            max_aqi=float(np.max(values)) if values.size else 0.0,
            anomaly_count=int(anomalies.sum()),
        )
        return cleaned, summary
