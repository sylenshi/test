"""Find 3-digit narcissistic numbers (水仙花数 / Armstrong numbers).

A 3-digit number is narcissistic when the sum of the cubes of its digits
equals the number itself. Results are printed and written to narcissistic.txt.
"""

from pathlib import Path


def is_narcissistic(n: int) -> bool:
    digits = [int(d) for d in str(n)]
    return sum(d ** 3 for d in digits) == n


def main() -> None:
    numbers = [n for n in range(100, 1000) if is_narcissistic(n)]
    lines = [str(n) for n in numbers]
    text = "\n".join(lines) + "\n"

    out = Path(__file__).with_name("narcissistic.txt")
    out.write_text(text, encoding="utf-8")

    print("3-digit narcissistic numbers:")
    print(text, end="")
    print(f"Wrote {len(numbers)} numbers to {out.name}")


if __name__ == "__main__":
    main()
