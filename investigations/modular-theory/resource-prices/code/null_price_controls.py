"""Exact register counts for extensive and nonextensive prices on two declared rays."""

from fractions import Fraction
from math import isqrt
from pathlib import Path
import json


def price(displacement, power):
    if power == "half":
        numerator = isqrt(displacement.numerator)
        denominator = isqrt(displacement.denominator)
        assert numerator**2 == displacement.numerator
        assert denominator**2 == displacement.denominator
        return Fraction(numerator, denominator)
    return displacement ** {"one": 1, "two": 2}[power]


def bell_count(rate, copies):
    return copies * rate.numerator // rate.denominator


def run():
    u, v = Fraction(9, 16), Fraction(25, 16)
    dilations = [Fraction(1, 4), Fraction(1), Fraction(4)]
    cases = []
    for left, right in [("one", "one"), ("two", "two"), ("half", "half"), ("one", "two")]:
        base_plus = price(u, left)
        base_minus = price(v, right)
        rows = []
        for dilation in dilations:
            plus = price(dilation*u, left)
            minus = price(v/dilation, right)
            ratio = plus*minus/(base_plus*base_minus)
            assert (ratio == 1) == (left == right or dilation == 1)
            finite = []
            for copies in (17, 127, 1000, 4096):
                n_plus = bell_count(plus, copies)
                n_minus = bell_count(minus, copies)
                finite_product = Fraction(n_plus*n_minus, copies**2)
                diff = plus*minus - finite_product
                assert 0 <= diff < (plus+minus)/copies
                finite.append({
                    "N": copies, "plus_Bell_pairs": n_plus, "minus_Bell_pairs": n_minus,
                    "intensive_product": str(finite_product), "product_error": str(diff),
                })
            rows.append({
                "lambda": str(dilation),
                "plus_price_ratio": str(plus/base_plus),
                "minus_price_ratio": str(minus/base_minus),
                "product_ratio": str(ratio), "finite_batches": finite,
            })
        # Joining four equal pieces permits an exact rational square-root check as well.
        join_plus = price(4*u, left)/(4*base_plus)
        join_minus = price(4*v, right)/(4*base_minus)
        assert (join_plus == 1) == (left == "one")
        assert (join_minus == 1) == (right == "one")
        cases.append({"powers": [left, right], "four_piece_join_ratio_plus": str(join_plus),
                      "four_piece_join_ratio_minus": str(join_minus), "boosts": rows})
    return {
        "scope": "Declared modular dilation benchmark. Each physical task is a specified batch of Bell tensors; its genuine log2 flattening rank equals the pair count. The counting schedule is supplied.",
        "initial_displacements": [str(u), str(v)], "cases": cases,
    }


if __name__ == "__main__":
    result = run()
    target = Path(__file__).resolve().parents[1] / "results" / "null_price_controls.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for case in result["cases"]:
        boost = case["boosts"][-1]
        print(case["powers"], "product ratio at lambda=4:", boost["product_ratio"],
              "four-piece join:", case["four_piece_join_ratio_plus"], case["four_piece_join_ratio_minus"])
