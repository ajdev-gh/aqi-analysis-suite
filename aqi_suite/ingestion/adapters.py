from dataclasses import dataclass
from pathlib import Path
import pandas as pd
import requests

from aqi_suite.domain.schema import AQIDataset


@dataclass
class CSVIngestionAdapter:
    path: Path

    def load(self) -> AQIDataset:
        frame = pd.read_csv(self.path)
        frame["timestamp"] = pd.to_datetime(frame["timestamp"], utc=True, errors="coerce")
        for col in ("pm25", "pm10", "aqi"):
            frame[col] = pd.to_numeric(frame[col], errors="coerce")
        frame = frame.dropna(subset=["timestamp"]).sort_values("timestamp").reset_index(drop=True)
        return AQIDataset(frame=frame)


@dataclass
class OpenMeteoAdapter:
    latitude: float
    longitude: float
    station_name: str = "OpenMeteo"
    timeout_s: float = 10.0

    def fetch(self) -> AQIDataset:
        url = "https://air-quality-api.open-meteo.com/v1/air-quality"
        params = {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "hourly": "pm10,pm2_5,us_aqi",
        }
        response = requests.get(url, params=params, timeout=self.timeout_s)
        response.raise_for_status()
        payload = response.json().get("hourly", {})
        frame = pd.DataFrame(
            {
                "timestamp": pd.to_datetime(payload.get("time", []), utc=True, errors="coerce"),
                "station": self.station_name,
                "pm25": pd.to_numeric(payload.get("pm2_5", []), errors="coerce"),
                "pm10": pd.to_numeric(payload.get("pm10", []), errors="coerce"),
                "aqi": pd.to_numeric(payload.get("us_aqi", []), errors="coerce"),
            }
        )
        return AQIDataset(frame=frame)
