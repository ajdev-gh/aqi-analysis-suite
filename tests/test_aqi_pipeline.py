from pathlib import Path

from aqi_suite.analysis.engine import AQIAnalysisEngine
from aqi_suite.ingestion.adapters import CSVIngestionAdapter
from aqi_suite.reporting.generator import ReportGenerator


def test_pipeline_end_to_end(tmp_path: Path) -> None:
    sample = Path(__file__).resolve().parents[1] / "data" / "samples" / "aqi_sample.csv"
    dataset = CSVIngestionAdapter(path=sample).load()
    engine = AQIAnalysisEngine(z_threshold=2.0)
    cleaned, summary = engine.summarize(dataset)

    assert summary.count == 6
    assert summary.anomaly_count >= 1
    assert "aqi_interp" in cleaned.columns

    preview = ReportGenerator(cache_dir=tmp_path).render_trend_preview(cleaned)
    assert preview.exists()
    assert preview.stat().st_size > 0
