# BUILD BRIEF — The 3-Ingredient Home Recipe That Tastes Expensive

- Slug: `u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f`
- Repo: `three-ingredient-expensive-recipe` (owner `lycann666`)
- Kit: single-level — `~/workspace/makefun/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f-kit/`
  - RULES: `...-kit/RULES.txt`
  - CLI: `...-kit/cli/makefun.mjs`
- Deliverable contract (RULES.txt): a program (`main.py`) writes one text to
  `/output/entry.txt`; sealed gate = UTF-8 text of **1–160 characters**, not
  only whitespace. One line only, naming the three ingredients and the one
  small trick that makes it taste like fine dining.

## Judge criteria (RULES.txt, most important first)

Judge persona: a home cook who has eaten in great restaurants on a small
budget, with zero patience for vague food poetry. Two lines at a time, no tie;
go through the criteria in order, the first one where they differ decides
unless a later one differs by much more. Length for its own sake does not count.

1. On-subject: one line of at most 160 characters — a 3-ingredient home
   recipe that tastes expensive, naming the three ingredients and the trick
   that elevates it. Off-subject loses to any on-subject line.
2. The line makes you want to cook and eat it tonight.
3. Exact ingredients and an exact elevating trick beat generic tasty claims.
4. Three ordinary ingredients anyone can buy and actually make at home.
5. The described result sounds like fine dining rather than a plain home dish.

Hard rule applied throughout the gate: **exactly 3 ingredients + 1 trick**.
The trick must be technique (browning, whipping, chilling, searing,
underbaking), never a smuggled 4th ingredient — no flaky-salt/lemon/oil/water
finish on top of three other ingredients. Dishes whose seasoning is inherent
in one of the three (Parmesan, feta, miso, sugar, dark chocolate) were
favoured over dishes that would read bland without salt.

## 20 candidates (distinct premises/angles)

1. Soft eggs: stir eggs in butter over the lowest heat, pull while glossy and barely set, finish with flaky salt. (110 chars — watch seed)
2. Crème brûlée: whisk 6 yolks, 2 cups heavy cream, 1/3 cup sugar; bake low till centers tremble, chill, broil sugared tops into crackling amber glass. (148)
3. Warm molten chocolate pots: melt 200g dark chocolate + 100g butter, fold in 3 eggs whipped to ribbons, bake 200°C/12 min till edges set, centers flow like sauce. (161 — over cap, trimmed in refinement)
4. Potato gratin: layer 1kg paper-thin potatoes with 2 cups heavy cream and 150g Gruyère; bake low 1 hour till cream thickens and top bronzes. (139)
5. Whipped feta toast: beat feta till cloud-soft, pile on thick toasted sourdough, drizzle warm honey so it pools in every ridge. (126)
6. Crispy chicken thighs, lemon halves, garlic cloves: start skin-down in a cold pan, don't move 12 min, till skin shatters and lemon turns jammy. (143)
7. Lemon posset: simmer 2 cups heavy cream with 2/3 cup sugar 3 min, stir in lemon juice off heat, chill 4 hours until set like silk. (130)
8. Spaghetti, butter, Parmesan: brown the butter till nutty, toss with hot pasta and finely grated Parmesan until every strand turns glossy. (137)
9. Cacio e pepe: toss hot spaghetti with finely grated pecorino and cracked black pepper off the heat until it clings as a glossy sauce. (133)
10. Charred cabbage wedges, butter, Parmesan: sear cut sides hard till deeply bronzed, baste in butter, shower with Parmesan crisped at the edges. (142)
11. Miso eggplant: halve eggplants, roast till silky, glaze with white miso + honey and broil until lacquered and caramel-dark. (123)
12. Baked brie in puff pastry with honey: wrap, bake till pastry is deep gold and cheese molten, drizzle honey over the crackling crust. (132)
13. Strawberries, aged balsamic, basil: slice, macerate 20 min until syrupy and jammy, tear basil over at the last second. (118)
14. Smash potatoes: boil baby potatoes, smash flat, roast in butter under Parmesan until edges turn lacy, crisp and golden. (119)
15. Brown-butter bananas: fry bananas in butter with brown sugar till edges caramelize into a glossy toffee sauce. (110)
16. Dates, goat cheese, prosciutto: stuff, wrap, broil till prosciutto crisps and cheese softens into the caramel-sweet centers. (124)
17. Carrots, butter, honey: roast hard till edges char, glaze in the pan until sticky, shiny and candy-sweet. (105)
18. Tomato soup: simmer canned tomatoes with butter and a halved onion 45 min, blend till velvet-smooth and sunset-orange. (118)
19. Mango sticky rice: fold warm coconut milk through sticky rice, rest till glossy, drape ripe mango slices over the top. (118)
20. Peanut butter cookies: mix peanut butter, sugar and egg, press with a fork, bake 10 min till edges crisp and centers stay chewy. (128)

## Pairwise elimination (head-to-head, judge criteria in order)

Round 1 — 10 pairs, winner first:
- 7 posset > 1 soft eggs: acid-set silk reads fine dining; eggs/butter/salt is a plain home dish and spends a slot on salt.
- 2 brûlée > 13 strawberries: a cooked classic with a crackling top beats a macerated fruit bowl.
- 3 chocolate > 20 cookies: molten restaurant dessert beats a home cookie.
- 4 gratin > 14 smash potatoes: layered gratin reads fine dining; smash potatoes read pub side.
- 5 feta toast > 17 carrots: a brunch plate you eat tonight beats a glazed side.
- 6 chicken > 10 cabbage: shattering-skin protein beats a cabbage side on appetite.
- 8 brown-butter spaghetti > 9 cacio e pepe: browning is an exact, believable trick; cacio's sauce without any liquid reads uncookable.
- 11 miso eggplant > 18 tomato soup: lacquered, caramel-dark glaze beats plain soup.
- 12 baked brie > 15 bananas: molten cheese in crackling pastry beats a sauce with nothing to serve it on.
- 16 dates > 19 mango rice: crisp/sweet/salty bite beats a version missing its sugar and salt.

Round 2 — 5 pairs, winner first:
- 2 brûlée > 7 posset: the name plus crackling amber glass is the stronger expensive signal.
- 3 chocolate > 4 gratin: criterion 2 — 12 minutes and warm tonight beats a 1-hour bake.
- 6 chicken > 5 feta toast: feta alone whips grainy (cookability doubt); chicken skin trick is exact.
- 8 spaghetti > 11 miso eggplant: universal tonight-appetite beats a niche vegetable main.
- 12 brie > 16 dates: molten centre and ordinary supermarket ingredients beat pricey, divisive prosciutto.

Round 3 — top 5 round-robin (chocolate, brûlée, spaghetti, brie, chicken):
- Chocolate 4–0; brûlée 3–1 (loses only to chocolate); spaghetti 2–2
  (beats brie and chicken — Parmesan seasons it, chicken has no salt);
  brie 1–3; chicken 0–4 (no-salt flaw decides every close pair).

Final — chocolate vs brûlée: tied on criterion 1 (both exactly 3 ingredients
+ technique trick, under cap). First difference is criterion 2: molten cakes
are cooked and eaten warm tonight in 12 minutes; brûlée must chill before
broiling. Per the judge brief that earlier criterion decides, and no later
criterion differs by much more (brûlée is cheaper, chocolate is as exact).
**Winner: molten chocolate cakes. Runner-up: crème brûlée.**

Refinement of the finalists (2 passes): #3 was 161 chars, over cap — dropped
"Warm"/"pots" for "cakes" (clearer dish, same appetite) to land at 157 with
the "flow like sauce" image kept; a ramekins variant (154) lost to the sauce
image on criterion 2. Splitting eggs into yolks/whites was rejected: it can
be misread as a 4th ingredient. #2 gained an exact temperature (150°C, 154
chars) as runner-up.

## Quality Gate scores (1–5 per judge criterion)

Winner — molten chocolate cakes:
1. On-subject: 5 — one line, 3 named ingredients, technique trick.
2. Cook/eat tonight: 5 — warm, molten, 12 minutes.
3. Exactness: 5 — 200g/100g/3 eggs, whipped to ribbons, 200°C/12 min, edges-set/centers-flow doneness cue.
4. Ordinary/cookable: 4 — supermarket ingredients; chocolate + butter are the pricier end of ordinary.
5. Fine dining: 5 — molten-centre chocolate cake is a restaurant dessert, and "flow like sauce" sells it.
**Total: 24/25.**

Runner-up — crème brûlée (154 chars):
1. On-subject: 5. 2. Tonight: 4 (must chill). 3. Exactness: 5 (6 yolks,
2 cups, 1/3 cup, 150°C, trembling centres). 4. Ordinary: 5 (yolks, cream,
sugar). 5. Fine dining: 5 (iconic name, crackling amber glass).
**Total: 24/25** — loses the head-to-head on criterion 2, which the judge
weighs before criteria 4–5.

- 3-second test: PASS — "Molten chocolate cakes" lands dish + texture
  instantly; ingredients and trick scan in one breath.
- Freshness test: PASS — not the generic pasta/eggs/avocado-toast lines this
  theme attracts; exact ratio + ribbon stage + flow cue distinguish it, and
  no 4th ingredient is smuggled in ("sauce" is a simile for the centre, not
  an ingredient).

## Winning entry

> Molten chocolate cakes: melt 200g dark chocolate + 100g butter, fold in 3 eggs whipped to ribbons, bake 200°C/12 min till edges set, centers flow like sauce.

- **Characters: 157 / 160 cap** (verified with Python `len()`).
- **3 ingredients:** (1) dark chocolate 200g, (2) butter 100g, (3) eggs ×3.
- **1 trick:** whip the eggs to ribbons and underbake at 200°C for 12 min —
  edges set, centres still flow like sauce. Technique only, no 4th ingredient.

## Cookability check (revision pass)

Step order as a home cook would actually run it, timed against the line:

1. Heat the oven to 200°C first — the 12-minute bake is the whole trick,
   so the oven must be at temperature before the batter exists.
2. Melt 200g dark chocolate with 100g butter together (~3 min, gentle heat);
   the butter keeps the chocolate glossy and pourable.
3. Whip 3 eggs to ribbons (~3–4 min) — pale, thick, falling in folds.
   This is the only leavening/structure in the recipe, which is why the
   line names the ribbon stage instead of just "beaten eggs".
4. Fold the eggs through the warm (not hot) chocolate so they do not
   scramble, divide into small ovenproof cups, bake 200°C for 12 min.
5. Doneness cue is in the line itself: edges set, centers flow. One minute
   less and the centre is raw batter; two minutes more and it is plain
   cake — the 12-minute mark is what makes it taste expensive.

Total hands-on ~10 min, bake 12 min, eaten warm the same night — which is
exactly why it beat the runner-up crème brûlée on judge criterion 2
(cook and eat it tonight) despite tying 24/25 overall. No salt, sugar, or
flour is missing by accident: dark chocolate carries the sweetness, and
adding any of them would break the exactly-3-ingredients rule.
