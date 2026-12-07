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