from dataclasses import dataclass
from pathlib import Path
import matplotlib
import pandas as pd
import seaborn as sns

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


@dataclass
class ReportGenerator:
    cache_dir: Path

    def __post_init__(self) -> None:
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def render_trend_preview(self, frame: pd.DataFrame, filename: str = "aqi_preview.png") -> Path:
        output_path = self.cache_dir / filename
        fig, ax = plt.subplots(figsize=(8, 4), dpi=120)
        sns.lineplot(data=frame, x="timestamp", y="aqi_interp", ax=ax, marker="o")
        anomalies = frame[frame.get("is_anomaly", False)]
        if not anomalies.empty:
            ax.scatter(anomalies["timestamp"], anomalies["aqi_interp"], color="crimson", zorder=5, label="Anomaly")
            ax.legend()
        ax.set_title("AQI Trend & Anomalies")
        ax.set_xlabel("Timestamp (UTC)")
        ax.set_ylabel("AQI")
        fig.tight_layout()
        fig.savefig(output_path)
        plt.close(fig)
        return output_path
