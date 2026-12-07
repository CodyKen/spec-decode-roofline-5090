import argparse
from pathlib import Path
import json
import math


def parse_args():
    parser = argparse.ArgumentParser(
        description="Plot timelines of goodput replays"
    )

    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=101)
    parser.add_argument(
        "--policies",
        type=str,
        default="nosd,k3,doc_table,ours_profile",
    )
    parser.add_argument("--bin", type=float, default=5)

    return parser.parse_args()


def load_run_data(run_dir, policy, seed):
    path = run_dir / f"{policy}_seed{seed}.json"

    with open(path, "r") as f:
        data = json.load(f)

    return data

def get_bin_index(timestamp, bin_size):
    return math.floor(timestamp / bin_size)


def group_by_time(records, time_key, bin_size):
    if bin_size <= 0:
        raise ValueError("Bin size must be positive")

    bins = {}

    for record in records:
        timestamp = record[time_key]

        if timestamp < 0:
            continue

        index = get_bin_index(timestamp, bin_size)

        if index not in bins:
            bins[index] = []

        bins[index].append(record)

    return bins

def compute_arrival_rate(requests, bin_size):
    bins = group_by_time(requests, "arrival_s", bin_size)

    if not bins:
        return {}

    arrival_rate = {}

    for index in range(max(bins) + 1):
        count = len(bins.get(index, []))
        arrival_rate[index] = count / bin_size

    return arrival_rate
    

def compute_queue_metrics(timeline, bin_size):
    bins = group_by_time(timeline, "t", bin_size)

    running = {}
    waiting = {}

    for index, records in bins.items():
        running_total = 0
        waiting_total = 0

        for record in records:
            running_total += record["vllm:num_requests_running"]
            waiting_total += record["vllm:num_requests_waiting"]

        running[index] = running_total / len(records)
        waiting[index] = waiting_total / len(records)

    return running, waiting

def main():
    args = parse_args()

    policies = args.policies.split(",")

    for policy in policies:
        data = load_run_data(args.run, policy, args.seed)

        print(f"Policy: {policy}")
        print(f"Requests: {len(data['requests'])}")
        print(f"Timeline samples: {len(data['timeline'])}")


if __name__ == "__main__":
    main()