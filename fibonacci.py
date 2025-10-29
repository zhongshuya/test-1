"""Generate Fibonacci numbers.

This module provides a simple `fibonacci(n)` function that yields the first
`n` Fibonacci numbers (starting from 0), and a CLI to print them.

Usage:
    python fibonacci.py --count 10

"""
from typing import List
import argparse


def fibonacci(n: int) -> List[int]:
    """Return a list with the first n Fibonacci numbers.

    Args:
        n: Number of Fibonacci numbers to generate. If n <= 0, returns [].

    Returns:
        A list of ints of length n containing the Fibonacci sequence starting
        from 0, 1, 1, 2, ...
    """
    if n <= 0:
        return []
    seq = [0]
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
    args = parser.parse_args()

    nums = fibonacci(args.count)
    print("\n".join(str(x) for x in nums))


if __name__ == "__main__":
    main()
