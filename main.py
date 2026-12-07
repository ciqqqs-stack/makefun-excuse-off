#!/usr/bin/env python3
"""One-line excuse-off entry: write a robot-style excuse for a production
outage to /output/entry.txt."""

import os

ENTRY = "The deploy failed because the load balancer and I had a disagreement about what 'healthy' means, and it won the argument at 3 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
