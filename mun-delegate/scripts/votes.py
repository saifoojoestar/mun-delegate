"""Evaluate only the numerical condition for a specified MUN vote."""
import argparse
from fractions import Fraction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("yes", "no", "abstain"):
        parser.add_argument(key, type=int)
    parser.add_argument("--base", required=True, choices=("cast", "present", "membership"))
    parser.add_argument("--members", type=int)
    parser.add_argument("--rule", required=True, help="majority, inclusive fraction or fixed positive count")
    a = parser.parse_args()
    if min(a.yes, a.no, a.abstain) < 0:
        parser.error("Counts cannot be negative")
    present = a.yes + a.no + a.abstain
    if a.base == "membership":
        if a.members is None or a.members < present:
            parser.error("Supply --members at least as large as attendance")
        base = a.members
    else:
        if a.members is not None:
            parser.error("--members only applies to membership")
        base = present if a.base == "present" else a.yes + a.no
    if not base:
        parser.error("Empty denominator. Check the chair's ruling.")
    if a.rule == "majority":
        required = base // 2 + 1
    elif a.rule.isdecimal() and int(a.rule) > 0:
        required = int(a.rule)
    else:
        try:
            ratio = Fraction(a.rule)
            if "/" not in a.rule or not 0 < ratio <= 1:
                raise ValueError
        except (ValueError, ZeroDivisionError):
            parser.error("Expected majority, a fraction such as 2/3 or a positive count")
        required = (base * ratio.numerator + ratio.denominator - 1) // ratio.denominator
    print(f"yes={a.yes} base={base} required={required} gap={max(0, required-a.yes)}")
    print("Numerical threshold met" if a.yes >= required else "Below numerical threshold")
    print("Check quorum, vetoes and other special rules separately.")


if __name__ == "__main__":
    main()
