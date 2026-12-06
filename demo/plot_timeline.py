import argparse
from pathlib import Path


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


def main():
    args = parse_args()


if __name__ == "__main__":
    main()