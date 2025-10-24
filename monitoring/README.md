# Valyu Event Monitoring

Simple script to monitor news and events using Valyu's search API.

## Setup

1. Install dependencies:
```bash
pip install requests
```

2. Edit `event_monitoring.py` and configure your settings (lines 10-26):

```python
# Search Settings
QUERY = "AI breakthroughs"  # What to search for
DOMAINS = ["bbc.com", "bbc.co.uk"]  # Specific domains (or [] for all)
INTERVAL_MINUTES = 20  # How often to search
MAX_RUNS = 3  # Number of runs (None = infinite)

# Filter Settings
RELEVANCE_THRESHOLD = 0.7  # 0.0-1.0 (higher = more relevant)
MAX_RESULTS = 10  # Max results per search
USE_TODAY_ONLY = True  # Only today's content
SEARCH_TYPE = "web"  # "web", "proprietary", or "all"
```

## Run

```bash
python3 event_monitoring.py
```

## Output

- Console: Real-time results
- File: `monitoring_results.txt` (continuously updated)

## Examples

**Monitor nuclear news from BBC:**
```python
QUERY = "nuclear energy"
DOMAINS = ["bbc.com", "bbc.co.uk"]
```

## Stop

Press `Ctrl+C` to stop monitoring.
