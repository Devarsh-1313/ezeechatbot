import os
import json

STATS_FILE = "data/stats.json"

def load_stats():
    if not os.path.exists(STATS_FILE):
        return {}
    with open(STATS_FILE, "r") as f:
        return json.load(f)

def save_stats(stats):
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f)

def update_stats(bot_id, tokens, unanswered, latency):
    stats = load_stats()

    if bot_id not in stats:
        stats[bot_id] = {
            "messages": 0,
            "total_latency": 0,
            "tokens": 0,
            "unanswered": 0
        }

    stats[bot_id]["messages"] += 1
    stats[bot_id]["total_latency"] += latency
    stats[bot_id]["tokens"] += tokens

    if unanswered:
        stats[bot_id]["unanswered"] += 1

    save_stats(stats)

def get_stats(bot_id):
    stats = load_stats().get(bot_id, {})

    if not stats:
        return {"message": "No stats found"}

    avg_latency = stats["total_latency"] / stats["messages"]

    cost = stats["tokens"] * 0.000002

    return {
        "total_messages": stats["messages"],
        "avg_latency_ms": avg_latency,
        "estimated_cost_usd": cost,
        "unanswered_questions": stats["unanswered"]
    }