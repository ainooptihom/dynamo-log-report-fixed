import json
from pathlib import Path

REPORT = Path("/app/report.json")

def test_report_exists():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT.exists(), "no report.json found"
    with open(REPORT) as f:
        json.load(f)

def test_total_requests():
    """Criterion 2: total_requests is a positive integer."""
    data = json.loads(REPORT.read_text())
    assert "total_requests" in data
    assert isinstance(data["total_requests"], int)
    assert data["total_requests"] > 0

def test_unique_ips():
    """Criterion 3: unique_ips is a positive integer."""
    data = json.loads(REPORT.read_text())
    assert "unique_ips" in data
    assert isinstance(data["unique_ips"], int)
    assert data["unique_ips"] > 0

def test_top_path():
    """Criterion 4: top_path is a non-empty string."""
    data = json.loads(REPORT.read_text())
    assert "top_path" in data
    assert isinstance(data["top_path"], str)
    assert len(data["top_path"]) > 0
