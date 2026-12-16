# KDP Ads Strategy Handbook

A substantive beginner manual for indie KDP authors managing Amazon Ads, using free local AI tools for keyword research, bid optimization, and performance tracking. Automate reporting with local LLMs and Ollama. No API keys required.

## Usage

Run the handbook commands below (no API keys required, runs locally with Ollama):

```bash
# 1. Install Ollama
#    Visit: https://ollama.ai

# 2. Pull a model
ollama pull llama2

# 3. Run the handbook with a book topic
python kdp_handbook.py --search "your book topic"

# 4. Generate keywords for your book topic
python kdp_handbook.py --search "cozy mystery"

# 5. Optimize bids with performance data
#    Format: python kdp_handbook.py --bids 0.30 0.45 0.25 --performance 100 2 5 80 1 3
#    (clicks and sales and spend per keyword, same order as bids)

# 6. Generate a performance report
python kdp_handbook.py --report --data ads_data.json
```

No API keys or subscriptions required. Runs entirely on your own machine with Ollama.

## What this is

Step-by-step guide to using free local AI tools for:
- Keyword research without paid services
- Bid optimization using local LLMs
- Performance tracking with offline tools

No API keys or subscriptions required. Runs entirely on your own machine with Ollama.

## Who this is for

Indie KDP authors, especially part-time or first-time authors with limited budgets and time. See idea.md for the concrete problem this solves.

## License

MIT LICENSE - Copyright (c) 2026 Asdale Dynamics, LLC

See LICENSE for full license text.