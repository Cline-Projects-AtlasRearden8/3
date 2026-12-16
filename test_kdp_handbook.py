"""Automated tests for KDP Ads Strategy Handbook - local AI edition."""

import json
import pytest


def test_find_keywords_returns_list():
    """Test that find_keywords returns a list of keywords."""
    from kdp_handbook import find_keywords
    keywords = find_keywords("cozy mystery")
    assert isinstance(keywords, list)
    assert len(keywords) > 0
    # All items should be strings
    for kw in keywords:
        assert isinstance(kw, str)


def test_find_keywords_has_expected_patterns():
    """Test that generated keywords contain expected patterns."""
    from kdp_handbook import find_keywords
    keywords = find_keywords("cozy mystery")
    patterns = ["cozy mystery book", "cozy mystery for beginners", "best cozy mystery book"]
    for pattern in patterns:
        assert any(pattern in kw for kw in keywords), f"Missing pattern: {pattern}"


def test_optimize_bids_with_good_cvr():
    """Test bid optimization with a good CVR (>1.5%) should recommend increase."""
    from kdp_handbook import optimize_bids
    result = optimize_bids(
        [0.50],
        {"clicks": [200], "sales": [50], "spend": [100], "keywords": ["test"]}
    )
    rec = result["recommendations"][0]
    assert rec["action"] == "increase", f"Expected 'increase' for good CVR, got '{rec['action']}'"
    assert rec["new_bid"] > rec["current_bid"], "New bid should be higher than current"


def test_optimize_bids_with_bad_cvr():
    """Test bid optimization with a bad CVR (<0.5%) should recommend decrease."""
    from kdp_handbook import optimize_bids
    # CVR = 1/500 = 0.2% which is clearly < 0.5%
    result = optimize_bids(
        [0.50],
        {"clicks": [500], "sales": [1], "spend": [100], "keywords": ["test"]}
    )
    rec = result["recommendations"][0]
    assert rec["action"] == "decrease", f"Expected 'decrease' for bad CVR, got '{rec['action']}'"
    assert rec["new_bid"] < rec["current_bid"], "New bid should be lower than current"


def test_optimize_bids_with_moderate_cvr():
    """Test bid optimization with moderate CVR (0.5-1.5%) should recommend keep."""
    from kdp_handbook import optimize_bids
    # CVR = 2/200 = 1.0% which is between 0.5-1.5%
    result = optimize_bids(
        [0.50],
        {"clicks": [200], "sales": [2], "spend": [100], "keywords": ["test"]}
    )
    rec = result["recommendations"][0]
    assert rec["action"] == "keep", f"Expected 'keep' for moderate CVR, got '{rec['action']}'"
    assert rec["new_bid"] == rec["current_bid"], "New bid should equal current"


def test_generate_report_contains_key_sections():
    """Test that generated report contains expected sections."""
    from kdp_handbook import generate_report
    ads_data = [
        {"keyword": "test-keyword", "clicks": 100, "sales": 5, "spend": 20.00},
        {"keyword": "test-keyword-2", "clicks": 50, "sales": 2, "spend": 10.00},
    ]
    report = generate_report(ads_data)
    assert "KDP ADS PERFORMANCE REPORT" in report
    assert "OVERALL" in report
    assert "CVR" in report
    assert "ACoS" in report


def test_generate_report_has_keyword_data():
    """Test report includes keyword-specific data."""
    from kdp_handbook import generate_report
    ads_data = [
        {"keyword": "cozy mystery book", "clicks": 124, "sales": 8, "spend": 24.80},
    ]
    report = generate_report(ads_data)
    assert "cozy mystery book" in report
    assert "124" in report  # clicks
    assert "24.80" in report  # spend


def test_sample_data_file():
    """Test that the script can generate a report from sample data."""
    import subprocess
    result = subprocess.run(
        ["python3", "kdp_handbook.py", "--report"],
        capture_output=True, text=True, cwd="/workspace/agent-labs/cline-lab/3"
    )
    assert result.returncode == 0, f"Script failed: {result.stderr}"
    assert "KDP ADS PERFORMANCE REPORT" in result.stdout


def test_license_file_exists():
    """Test that LICENSE file exists with correct copyright."""
    with open("/workspace/agent-labs/cline-lab/3/LICENSE") as f:
        content = f.read()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content


def test_readme_has_usage_section():
    """Test that README.md has a Usage section."""
    with open("/workspace/agent-labs/cline-lab/3/README.md") as f:
        content = f.read()
    # Check for "Usage" as a section heading (with ## or #)
    lines = content.split("\n")
    in_usage = False
    found_usage = False
    for line in lines:
        if line.strip() == "## Usage":
            found_usage = True
            break
        if line.strip().startswith("## ") and in_usage:
            # We passed the Usage section without finding it
            break
        if line.strip() == "# Usage":
            found_usage = True
            break
    assert found_usage, "README.md must contain a ## Usage section"


def test_idea_mdc_has_verdict_build():
    """Test that idea.md has VERDICT: BUILD."""
    with open("/workspace/agent-labs/cline-lab/3/idea.md") as f:
        content = f.read()
    assert "VERDICT: BUILD" in content
