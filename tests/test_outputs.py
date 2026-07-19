import json
from pathlib import Path

EXPECTED = {"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}


def _load_report():
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    assert path.stat().st_size > 0, "report.json is empty"
    return json.loads(path.read_text())


def test_report_has_required_fields():
    report = _load_report()
    for key in EXPECTED:
        assert key in report, f"missing field: {key}"


def test_total_requests():
    assert _load_report()["total_requests"] == EXPECTED["total_requests"]


def test_unique_ips():
    assert _load_report()["unique_ips"] == EXPECTED["unique_ips"]


def test_top_path():
    assert _load_report()["top_path"] == EXPECTED["top_path"]
