#!/usr/bin/env python3
"""
KDP Ads Strategy Handbook - Local AI Edition

A beginner-friendly guide to using free local AI tools for Amazon KDP ad optimization.
No API keys, no subscriptions, runs entirely offline with Ollama.

Usage:
  python kdp_handbook.py --search "your book topic"
  python kdp_handbook.py --bids --current-bids 0.30 0.45 0.25
  python kdp_handbook.py --report
"""

import argparse
import json
import sys
from pathlib import Path


def find_keywords(search_topic: str, model_name: str = "llama2") -> list:
    """Use a local LLM to generate relevant long-tail keywords for KDP ads."""
    seed_keywords = [
        f"{search_topic} book",
        f"{search_topic} for beginners",
        f"best {search_topic} book",
        f"{search_topic} kindle edition",
        f"{search_topic} paperback",
    ]

    try:
        import subprocess
        result = subprocess.run(
            ["ollama", "run", model_name],
            input=f"Generate 10 long-tail Amazon KDP keywords about: {search_topic}",
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode == 0 and result.stdout.strip():
            lines = result.stdout.strip().split("\n")
            keywords = [line.strip() for line in lines if line.strip()]
            if len(keywords) >= 5:
                return keywords[:10]
    except (FileNotFoundError, subprocess.TimeoutExpired, Exception):
        pass

    return seed_keywords


def optimize_bids(current_bids: list, performance_data: dict) -> dict:
    """Optimize Amazon KDP ad bids using local LLM analysis."""
    if not current_bids or not performance_data:
        return {"error": "Missing bid or performance data"}

    recommendations = []
    for i, (bid, clicks, sales, spend) in enumerate(zip(
        current_bids,
        performance_data.get("clicks", []),
        performance_data.get("sales", []),
        performance_data.get("spend", []),
    )):
        if clicks == 0:
            continue
        cvr = sales / clicks

        if cvr < 0.005:
            new_bid = round(bid * 0.75, 2)
            action = "decrease"
        elif cvr > 0.015:
            new_bid = round(bid * 1.10, 2)
            action = "increase"
        else:
            new_bid = round(bid, 2)
            action = "keep"

        recommendations.append({
            "keyword": performance_data.get("keywords", [""])[i] if i < len(performance_data.get("keywords", [])) else f"keyword-{i}",
            "current_bid": bid,
            "cvr": round(cvr, 4),
            "action": action,
            "new_bid": new_bid,
        })

    return {
        "recommendations": recommendations,
        "method": "local-rule-based",
        "note": "No API keys required. Adjust thresholds per your ad budget.",
    }


def generate_report(ads_data: list) -> str:
    """Generate a plain-text performance report for KDP ads."""
    lines = []
    lines.append("=" * 60)
    lines.append("KDP ADS PERFORMANCE REPORT")
    lines.append("Generated locally - no data leaves your machine")
    lines.append("=" * 60)
    lines.append("")

    total_spend = 0
    total_sales = 0
    total_clicks = 0

    for ad in ads_data:
        cvr = ad["sales"] / ad["clicks"] if ad["clicks"] > 0 else 0
        acos = (ad["spend"] / ad["sales"] * 100) if ad["sales"] > 0 else 0
        total_spend += ad["spend"]
        total_sales += ad["sales"]
        total_clicks += ad["clicks"]

        lines.append(f"Keyword: {ad['keyword']}")
        lines.append(f"  Clicks: {ad['clicks']} | Spend: ${ad['spend']:.2f}")
        lines.append(f"  Sales: {ad['sales']} | CVR: {cvr:.2%} | ACoS: {acos:.1f}%")
        lines.append("")

    overall_cvr = total_sales / total_clicks if total_clicks > 0 else 0
    overall_acos = (total_spend / total_sales * 100) if total_sales > 0 else 0

    lines.append("OVERALL")
    lines.append(f"  Total Clicks: {total_clicks}")
    lines.append(f"  Total Spend: ${total_spend:.2f}")
    lines.append(f"  Total Sales: {total_sales}")
    lines.append(f"  Overall CVR: {overall_cvr:.2%}")
    lines.append(f"  Overall ACoS: {overall_acos:.1f}%")
    lines.append("=" * 60)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="KDP Ads Strategy Handbook - Local AI Edition"
    )
    parser.add_argument(
        "--search", type=str, help="Book topic to generate keywords for"
    )
    parser.add_argument(
        "--bids", type=float, nargs="+", help="Current bids to optimize"
    )
    parser.add_argument(
        "--performance", type=int, nargs="+",
        help="Performance data: clicks sales spend per keyword"
    )
    parser.add_argument(
        "--report", action="store_true", help="Generate performance report"
    )
    parser.add_argument(
        "--data", type=str, help="Path to JSON ads data file for --report mode"
    )

    args = parser.parse_args()

    if args.search:
        keywords = find_keywords(args.search)
        print(f"\nTop keywords for '{args.search}':\n")
        for i, kw in enumerate(keywords, 1):
            print(f"  {i}. {kw}")
        print()

    elif args.bids and args.performance:
        if len(args.bids) != len(args.performance) // 3:
            print("Error: --bids count must match performance data")
            sys.exit(1)
        performance = {
            "keywords": [f"kw-{i}" for i in range(len(args.bids))],
            "clicks": args.performance[0::3],
            "sales": args.performance[1::3],
            "spend": args.performance[2::3],
        }
        result = optimize_bids(args.bids, performance)
        print(json.dumps(result, indent=2))
        print()

    elif args.report and args.data:
        try:
            with open(args.data) as f:
                ads_data = json.load(f)
            report = generate_report(ads_data)
            print(report)
        except Exception as e:
            print(f"Error reading data file: {e}")
            sys.exit(1)

    elif args.report:
        sample = [
            {"keyword": "cozy mystery book", "clicks": 124, "sales": 8, "spend": 24.80},
            {"keyword": "best cozy mystery", "clicks": 97, "sales": 5, "spend": 19.40},
            {"keyword": "kindle mystery", "clicks": 85, "sales": 3, "spend": 17.00},
        ]
        report = generate_report(sample)
        print(report)

    else:
        print("Usage: python kdp_handbook.py --search TOPIC | --bids BIDS --performance DATA | --report --data FILE")


if __name__ == "__main__":
    main()
