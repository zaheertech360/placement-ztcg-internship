import argparse
import json
import random
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_TIME = datetime(
    2027, 1, 1, 9, 0, 0,
    tzinfo=timezone.utc
)

USERS = [
    "user_101",
    "user_202",
    "user_303",
    "user_404",
    "user_505"
]

SYNTHETIC_IPS = [
    "192.0.2.10",
    "192.0.2.20",
    "198.51.100.15",
    "198.51.100.25",
    "203.0.113.10",
    "203.0.113.20"
]

API_ENDPOINTS = [
    "/api/profile",
    "/api/dashboard",
    "/api/orders",
    "/api/products",
    "/api/settings"
]


def create_event(rng, index, event_type):

    timestamp = BASE_TIME + timedelta(
        seconds=index * 30
    )

    user = rng.choice(USERS)
    ip = rng.choice(SYNTHETIC_IPS)

    event = {
        "event_id": f"EVT-{index:04d}",
        "timestamp": timestamp.isoformat(),
        "source_ip": ip,
        "username": user,
        "event_type": event_type,
        "source": "synthetic_security_lab"
    }

    if event_type == "login_success":
        event.update({
            "status": "success",
            "endpoint": "/auth/login",
            "severity": "low"
        })

    elif event_type == "login_failure":
        event.update({
            "status": "failed",
            "endpoint": "/auth/login",
            "reason": "invalid_credentials",
            "severity": "medium"
        })

    elif event_type == "idor_probe":
        event.update({
            "status": "denied",
            "endpoint": "/api/users/202/orders",
            "requested_user": "user_202",
            "resource_owner": "user_202",
            "severity": "high",
            "reason": "unauthorized_resource_access"
        })

    elif event_type == "api_request":
        event.update({
            "status": "success",
            "endpoint": rng.choice(API_ENDPOINTS),
            "http_method": "GET",
            "http_status": 200,
            "severity": "low"
        })

    return event


def generate_events(count, seed):

    rng = random.Random(seed)

    event_types = (
        ["login_success"] * 30 +
        ["api_request"] * 30 +
        ["login_failure"] * 25 +
        ["idor_probe"] * 15
    )

    events = []

    for index in range(1, count + 1):

        event_type = rng.choice(event_types)

        event = create_event(
            rng,
            index,
            event_type
        )

        events.append(event)

    return events


def main():

    parser = argparse.ArgumentParser(
        description="Synthetic SIEM security log generator"
    )

    parser.add_argument(
        "--count",
        type=int,
        default=100,
        help="Number of events"
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=2027,
        help="Random seed"
    )

    parser.add_argument(
        "--output",
        default="logs/synthetic_security_logs.jsonl",
        help="Output JSONL file"
    )

    args = parser.parse_args()

    if args.count < 1:
        parser.error("Count must be at least 1")

    events = generate_events(
        args.count,
        args.seed
    )

    output_path = Path(args.output)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with output_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        for event in events:
            file.write(
                json.dumps(event) + "\n"
            )

    summary = Counter(
        event["event_type"] for event in events
    )

    print("Synthetic security logs generated.")
    print(f"Total events: {len(events)}")
    print(f"Output file: {output_path}")
    print("Event summary:")

    for event_type, total in sorted(summary.items()):
        print(f"{event_type}: {total}")


if __name__ == "__main__":
    main()
