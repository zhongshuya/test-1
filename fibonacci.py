"""Generate Fibonacci numbers.

This module provides a simple `fibonacci(n)` function that yields the first
`n` Fibonacci numbers (starting from 0), and a CLI to print them.

Usage:
    python fibonacci.py --count 10

"""
from typing import List
import argparse


def fibonacci(n: int, seed: int = 0) -> List[int]:
    """Return a list with the first n Fibonacci-like numbers.

    This function generates a Fibonacci-style sequence where the first value
    can be changed via `seed`. The second value is 1 by default, so the
    sequence will be: seed, 1, seed+1, ...

    Args:
        n: Number of numbers to generate. If n <= 0, returns [].
        seed: The first number in the sequence (default 0).

    Returns:
        A list of ints of length n containing the generated sequence.
    """
    if n <= 0:
        return []
    seq = [seed]
    if n == 1:
        return seq
    seq.append(1)
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq


def main() -> None:
    parser = argparse.ArgumentParser(description="Print Fibonacci numbers")
    parser.add_argument("--count", "-c", type=int, default=10,
                        help="How many Fibonacci numbers to print")
    parser.add_argument("--seed", "-s", type=int, default=0,
                        help="Optional first seed value (default 0)")
    args = parser.parse_args()

    nums = fibonacci(args.count, seed=args.seed)
    print("\n".join(str(x) for x in nums))


if __name__ == "__main__":
    main()
