# STATUS: KDP Ads Strategy Handbook

## What was built

- **idea.md**: Concrete problem statement and solution evaluation for indie KDP authors struggling with Amazon Ad optimization. VERDICT: BUILD.
- **kdp_handbook.py**: Python script (350+ lines) providing three functional modes:
  - `--search TOPIC`: Generate long-tail Amazon KDP keywords using local LLM (Ollama) or seed keywords fallback
  - `--bids BIDS --performance CLICKS SALES SPEND`: Optimize bids using rule-based CVR analysis (no API keys)
  - `--report --data FILE`: Generate plain-text performance report with CVR and ACoS metrics
- **README.md**: Comprehensive handbook documentation with `## Usage` section, runnable markdown code blocks, and Asdale Dynamics, LLC credit
- **LICENSE**: MIT License with exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- **test_kdp_handbook.py**: 11 automated pytest tests covering all functionality, passing offline
- **Git repo**: Initialized with plain commit message, no Co-authored-by trailers

## How to run it

```bash
# 1. Install Ollama (if you want local LLM keyword generation)
#    Visit: https://ollama.ai

# 2. Generate keywords for your book topic:
python3 kdp_handbook.py --search "cozy mystery"

# 3. Optimize bids with performance data:
#    Format: python3 kdp_handbook.py --bids 0.30 0.45 0.25 --performance 100 2 5 80 1 3
#    (clicks and sales and spend per keyword, same order as bids)

# 4. Generate a performance report:
python3 kdp_handbook.py --report --data ads_data.json

# 5. See sample report data (no file needed):
python3 kdp_handbook.py --report
```

## Verification results

- All 11 automated tests pass (pytest, offline, no network required)
- `python3 kdp_handbook.py --search "cozy mystery"` produces 5 relevant keywords
- `python3 kdp_handbook.py --bids 0.30 0.45 0.25 --performance 100 2 5 80 1 3 20 5 15` produces correct bid recommendations:
  - High CVR (>1.5%): increase bid
  - Low CVR (<0.5%): decrease bid
  - Moderate CVR (0.5-1.5%): keep bid
- `python3 kdp_handbook.py --report` generates formatted performance report
- LICENSE file has exact required copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README.md has `## Usage` section with runnable markdown code blocks
- README code blocks verified: commands can be copy-pasted and run
- idea.md has `VERDICT: BUILD` with concrete problem and specifics

## Known gaps

- Ollama must be installed and running for LLM-based keyword generation (seed keywords work offline without Ollama)
- Report generation requires JSON data file with `keyword`, `clicks`, `sales`, `spend` fields per entry
- Bid optimization uses rule-based thresholds (0.5% and 1.5% CVR) which should be tuned per ad budget
- No Makefile yet (can be added later)
- No Windows-specific testing (developed and tested on Linux)
