import requests
import time
import json
from datetime import datetime

# ============================================================================
# CONFIGURATION - Edit these values
# For production purpose in Python we recommend using the Valyu Python SDK
# >pip install valyu
# Find out more: https://docs.valyu.ai/sdk/python-sdk
# ============================================================================

API_KEY = "your-valyu-api-key"
API_URL = "https://api.valyu.ai"

# Search Settings
QUERY = "canada trade talks"  # What to search for
DOMAINS = ["bbc.com", "bbc.co.uk"]  # Domains to search (leave empty [] for all)
INTERVAL_MINUTES = 20  # How often to search
MAX_RUNS = 3  # Number of searches to run (None = infinite)

# Filter Settings
RELEVANCE_THRESHOLD = 0.7  # 0.0 to 1.0 (higher = more relevant)
MAX_RESULTS = 10  # Maximum results per search
USE_TODAY_ONLY = True  # Only search today's content
SEARCH_TYPE = "web"  # "web", "proprietary", or "all"

# Output Settings
OUTPUT_FILE = "monitoring_results.txt"

# ============================================================================


def log(message):
    """Print and save to file."""
    print(message)
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")


def search():
    """Perform the search with configured parameters."""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    today = datetime.now().strftime('%Y-%m-%d')

    log(f"\n{'='*80}")
    log(f"🔍 Searching at {timestamp}")
    log(f"{'='*80}")

    # Build payload
    payload = {
        "query": QUERY,
        "search_type": SEARCH_TYPE,
        "max_num_results": MAX_RESULTS,
        "relevance_threshold": RELEVANCE_THRESHOLD,
        "response_length": "medium"
    }

    if DOMAINS:
        payload["included_sources"] = DOMAINS

    if USE_TODAY_ONLY:
        payload["start_date"] = today

    log(f"\n📤 REQUEST:")
    log(f"URL: {API_URL}/v1/deepsearch")
    log(f"Payload:\n{json.dumps(payload, indent=2)}")

    try:
        response = requests.post(
            f"{API_URL}/v1/deepsearch",
            headers={
                "Content-Type": "application/json",
                "x-api-key": API_KEY
            },
            json=payload,
            timeout=65
        )

        log(f"\n📥 RESPONSE:")
        log(f"Status: {response.status_code}")

        if not response.ok:
            log(f"❌ Error:\n{json.dumps(response.json(), indent=2)}")
            return

        data = response.json()
        log(f"\n📋 FULL RESPONSE:\n{json.dumps(data, indent=2)}")

        # Display results
        if "results" in data and data["results"]:
            log(f"\n📰 Found {len(data['results'])} results:\n")
            for idx, result in enumerate(data["results"], 1):
                log(f"{idx}. {result.get('title', 'No title')}")
                log(f"   URL: {result.get('url', 'No URL')}")
                log(f"   {result.get('snippet', 'No snippet')}\n")
        else:
            log("ℹ️  No results found")

    except requests.exceptions.Timeout:
        log("⏱️  Request timed out")
    except Exception as e:
        log(f"❌ Error: {str(e)}")


def main():
    """Main monitoring loop."""
    start = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    header = f"""
{'='*80}
🚀 VALYU EVENT MONITORING
{'='*80}
Start Time: {start}
Query: '{QUERY}'
Domains: {', '.join(DOMAINS) if DOMAINS else 'All'}
Interval: {INTERVAL_MINUTES} minutes
Max Runs: {'Infinite' if MAX_RUNS is None else MAX_RUNS}
Relevance: {RELEVANCE_THRESHOLD}
Today Only: {USE_TODAY_ONLY}
Output: {OUTPUT_FILE}
{'='*80}
"""
    log(header)

    try:
        run = 0
        while True:
            run += 1
            log(f"\n\n{'#'*80}")
            log(f"# RUN {run}" + (f" of {MAX_RUNS}" if MAX_RUNS else ""))
            log(f"{'#'*80}")

            search()

            if MAX_RUNS and run >= MAX_RUNS:
                log(f"\n✅ Completed {MAX_RUNS} runs")
                break

            log(f"\n⏳ Next search in {INTERVAL_MINUTES} minutes...")
            time.sleep(INTERVAL_MINUTES * 60)

    except KeyboardInterrupt:
        log(f"\n👋 Stopped after {run} runs")
    except Exception as e:
        log(f"\n❌ Fatal error: {str(e)}")

    end = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log(f"\n{'='*80}")
    log(f"Ended: {end} | Total Runs: {run}")
    log(f"{'='*80}")


if __name__ == "__main__":
    main()
