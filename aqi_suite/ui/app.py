from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from aqi_suite.analysis.engine import AQIAnalysisEngine
from aqi_suite.ingestion.adapters import CSVIngestionAdapter
from aqi_suite.reporting.generator import ReportGenerator


class AQIDesktopApp:
    def __init__(self, root: tk.Tk, sample_csv: Path | None = None, cache_dir: Path | None = None) -> None:
        self.root = root
        self.root.title("AQI Analysis Suite")
        self.root.geometry("900x600")

        self.engine = AQIAnalysisEngine()
        default_cache = cache_dir or (Path.home() / ".cache" / "aqi-analysis-suite")
        self.reporter = ReportGenerator(cache_dir=default_cache)
        self._preview_image: tk.PhotoImage | None = None

        self._build_ui()

        if sample_csv and sample_csv.exists():
            self.load_csv(sample_csv)

    def _build_ui(self) -> None:
        toolbar = ttk.Frame(self.root, padding=8)
        toolbar.pack(fill=tk.X)

        ttk.Button(toolbar, text="Load CSV", command=self._on_open_csv).pack(side=tk.LEFT, padx=(0, 8))
        self.summary_var = tk.StringVar(value="No dataset loaded.")
        ttk.Label(toolbar, textvariable=self.summary_var).pack(side=tk.LEFT)

        self.preview_label = ttk.Label(self.root, anchor=tk.CENTER)
        self.preview_label.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    def _on_open_csv(self) -> None:
        selected = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if selected:
            self.load_csv(Path(selected))

    def load_csv(self, path: Path) -> None:
        try:
            dataset = CSVIngestionAdapter(path=path).load()
            cleaned, summary = self.engine.summarize(dataset)
            preview_path = self.reporter.render_trend_preview(cleaned)
            self._preview_image = tk.PhotoImage(file=str(preview_path))
            self.preview_label.configure(image=self._preview_image)
            self.summary_var.set(
                f"Rows: {summary.count} | Mean: {summary.mean_aqi:.1f} | "
                f"Median: {summary.median_aqi:.1f} | P95: {summary.p95_aqi:.1f} | "
                f"Anomalies: {summary.anomaly_count}"
            )
        except Exception as exc:
            messagebox.showerror("AQI Analysis Error", str(exc))


def run_app(sample_csv: Path | None = None) -> int:
    root = tk.Tk()
    AQIDesktopApp(root=root, sample_csv=sample_csv)
    root.mainloop()
    return 0
