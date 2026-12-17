# AQI Analysis Suite

Cross-platform AQI Data Analysis desktop application built in Python 3.14 with OOP, NumPy, Pandas, Matplotlib, Seaborn, and Tkinter.

## Usage Modes

### 1. Source (`python -m`)
```bash
python -m aqi_suite.main
```

### 2. Nix Flake Build (creates `result/bin/aqi-analysis-suite`)
```bash
nix develop
pytest -v
nix build .#default
./result/bin/aqi-analysis-suite
```

### 3. Dated Commit History & Release Tag
```bash
./scripts/commit_history.sh v0.1.0 origin main
```

### 4. GitHub Actions Release Artifacts
Pushing a `v*` tag or running `workflow_dispatch` builds and attaches:
- `AQIAnalysisSuite-linux-x64`
- `AQIAnalysisSuite-macos-arm64`
- `AQIAnalysisSuite-windows-x64.exe`
