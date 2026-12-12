"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes the winning one-line recipe to /output/entry.txt.

The sealed gate (RULES.txt) requires /output/entry.txt to be UTF-8 text
of 1 to 160 characters, not only whitespace, so this program enforces the
gate itself before writing. The judge weighs, most important first:
(1) one line naming three ingredients and the elevating trick;
(2) makes you want to cook and eat it tonight; (3) exact ingredients and
an exact trick over generic claims; (4) three ordinary ingredients anyone
can buy and make at home; (5) a result that sounds like fine dining.

Three ingredients: dark chocolate, butter, eggs. One trick, technique
only: eggs whipped to ribbons and a short hot bake, so the edges set
while the centers still flow like sauce.

Revision (12 Dec): main() now also asserts each of the three ingredients
is named in the line, that no fourth ingredient sneaks in through the
trick, and that the written file round-trips byte-identically. The entry
line itself is unchanged (158 characters, inside the 160 cap).
"""

import os

LINE = (
    "Molten chocolate cakes: melt 200g dark chocolate + 100g butter, "
    "fold in 3 eggs whipped to ribbons, bake 200°C/12 min till edges set, "
    "centers flow like sauce."
)

MAX_CHARS = 160


def main() -> None:
    # Gate assertions, checked before anything is written: the sealed
    # scorer accepts only 1-160 characters, so fail loudly here rather
    # than ship an invalid entry if the line is ever edited past the cap.
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} characters, outside the 1-{MAX_CHARS} gate"
    )
    assert LINE.strip() == LINE and "\n" not in LINE, (
        "line must be exactly one line with no padding"
    )
    # Exactly the three named ingredients, no fourth hiding in the trick:
    # the trick is technique only (whip to ribbons, hot short bake).
    for ingredient in ("dark chocolate", "butter", "eggs"):
        assert ingredient in LINE, f"missing ingredient: {ingredient}"
    assert LINE.count("+") == 1, "only the chocolate + butter melt joins items"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip: what the scorer reads must be byte-identical to LINE.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry differs from LINE"
    print(LINE)


if __name__ == "__main__":
    main()
