from pathlib import Path
import sys

from aqi_suite.ui.app import run_app


def main() -> int:
    default_sample = Path(__file__).resolve().parents[1] / "data" / "samples" / "aqi_sample.csv"
    arg_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_sample
    return run_app(sample_csv=arg_path if arg_path.exists() else None)


if __name__ == "__main__":
    raise SystemExit(main())
