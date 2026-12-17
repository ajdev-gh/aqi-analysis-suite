from dataclasses import dataclass
import pandas as pd


REQUIRED_COLUMNS = ("timestamp", "station", "pm25", "pm10", "aqi")


@dataclass(frozen=True)
class AQIReading:
    timestamp: str
    station: str
    pm25: float
    pm10: float
    aqi: float


@dataclass
class AQIDataset:
    frame: pd.DataFrame

    def __post_init__(self) -> None:
        missing = [col for col in REQUIRED_COLUMNS if col not in self.frame.columns]
        if missing:
            raise ValueError(f"Missing required AQI columns: {', '.join(missing)}")
