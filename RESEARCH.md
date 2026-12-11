# Research: 3-Ingredient Home Recipe

## 1. Requirements

Source: coordinator-verified facts supplied in this conversation. No files or external sources were read.

Bounty: "The 3-Ingredient Home Recipe That Tastes Expensive"; slug `u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f`.
Free entry; $2 total, split $1 / $0.60 / $0.40 among the top three. Opened 2026-12-11T07:49Z; closes 2026-12-12T21:50Z. Supplied snapshot: 72 submissions.

- Gate: `/output/entry.txt`, UTF-8, 1-160 characters, not whitespace-only.
- Sponsor: one line, at most 160 characters, naming three ingredients and one trick; any language; specific and cookable.
- Combined target: one line at most 140 characters, exactly three named edible ingredients and one precise trick. Count separately added salt, oil and garnishes as ingredients.
- Use ordinary, buyable ingredients and a credible restaurant-level result. Avoid implied extra ingredients.
- Harness: deterministic `main.py` writes `entry.txt` under `$MAKEFUN_OUTPUT_DIR`; no network. Planned repository: `recipe-3-ingredient-20261211`.

## 2. Rules

Judge: `glm-5.3-flash`. Pairwise comparisons run in both presentation orders with a 1-5 margin; Bradley-Terry combines the results.

Criteria, in the supplied priority order:

1. C1: on subject, three ingredients plus one trick, within 160 characters; otherwise loses.
2. C2: makes the reader want to cook and eat it tonight.
3. C3: exact ingredients and an exact trick.
4. C4: ordinary ingredients, practically buyable and makeable.
5. C5: a fine-dining result.

Blind rounds: 2026-12-11T20:29Z, 2026-12-12T09:09Z, and the final at 2026-12-12T21:50Z. The board is hidden; metrics, rival recipe lines and scores are withheld. Title frequencies cannot establish rank or winning wording.

Development uses house anchors/rungs. The final uses a top-500 Swiss playoff with five rounds. Other supplied mechanics: three fixed texts; byte-copies receive no playoff. Do not infer the undisclosed text contents.

Tie order: playoff result, then smaller byte length, then earlier entry. `Force_Last`: at most five uses per day, one place per use. Keep the final line fixed and reproducible; verify both character and UTF-8 byte counts before building.

## 3. Rank/Field

The supplied snapshot has 72 submissions. The board, metrics, rival recipe lines and scores are hidden. No leader, score gap or winning recipe can be identified. This analysis uses coordinator-verified titles only; no competitor entry text was available to read.

Counts below are supplied title frequencies out of 72. They overlap: paired terms retain separate counts and do not establish co-occurrence. The criterion mappings are our hypotheses about appeal and differentiation, not measured judge preferences.

| Saturated title pattern | Count(s) | Criteria and implication |
| --- | --- | --- |
| Butter-led richness | butter 28 | C4: familiar staple. C5: richness alone offers little distinction in this crowded field. |
| Lemon-led brightness | lemon 14 | C2: fresh, appetizing promise. C3: needs an exact action to make the trick concrete. |
| Browning transformation | brown 13 | C3/C5: visible technique and deeper flavor; merely naming browning repeats a common signal. |
| Miso umami | miso 9 | C5: savory depth. C4: access varies; an ordinary substitute would consume scarce space. |
| Chicken dinner | chicken 9; thighs 5 | C2/C4: clear dinner appeal; timing and doneness must remain plausible within a short line. |
| Cabbage / char cues | cabbage 8; charred 5 | C4/C5: cheap produce with a restaurant cue, but both signals already recur. |
| Crisp texture / pan method | crisp 7; pan 7 | C2: texture sells. C3: a pan is equipment; specify the actual transformation. |
| Steakhouse promise | steakhouse 5 | C5: direct luxury cue. C3: a label needs a cookable technique behind it. |
| Gnocchi / sage cues | gnocchi 5; sage 5 | C2/C4: recognizable comfort; title counts alone cannot prove any particular pairing. |
| Salt emphasis | salt 5 | C1/C3: salt counts as an ingredient; naming it cannot conceal a fourth edible addition. |
| Spaghetti comfort | spaghetti 5 | C2/C4: easy dinner recognition; C3 needs a precise method with three ingredients. |
| Mushroom savor | mushrooms 5 | C2/C5: meaty appeal; a specific texture change can carry the premium result. |

Dessert titles also include mousse, sabayon and pear-blue-cheese-hot-honey concepts. No counts or recipe details were supplied for them. Dessert is represented; its relative rank and saturation remain unknown.

## 4. Strategy

Differentiate through transformation and texture. Avoid butter-lemon, miso, chicken-thigh, charred-cabbage and gnocchi-sage routes. Distinctiveness is a title-level hypothesis, not evidence of an unoccupied niche.

Six candidates, each with exactly three named edible ingredients and one main trick. Routine assembly supports that trick; no extra salt, oil or garnish is assumed.

1. Caramel crust: `Banana, sugar, Greek yogurt: sear the sugared cut face in a dry nonstick pan for a glassy caramel crust over yogurt.`
2. Moisture removal: `Mushrooms, eggs, Parmesan: dry-fry mushrooms until their water is gone, then fold into soft scrambled eggs with Parmesan.`
3. Temperature contrast: `Strong coffee, vanilla ice cream, cocoa: pour piping-hot coffee over cocoa-dusted ice cream for instant affogato.`
4. Curing: `Tomatoes, salt, ricotta: salt-cure thin tomato slices for 15 min, drain, then drape over ricotta for a bright, silky carpaccio.`
5. Blistering: `Red grapes, ricotta, bread: blister grapes in a dry pan until their skins split, then pile onto ricotta-spread bread.`
6. Upside-down baking: `Onion, puff pastry, Parmesan: bake thin onion rounds under cheese and pastry on parchment, 220C/20 min; flip into crisp tarts.`

Python reverified all six exact lengths, single-line ASCII and three distinct listed ingredients. Ingredient accounting was also reviewed manually. Character and UTF-8 byte counts are equal. Purchased puff pastry and ice cream each count as one recipe ingredient; this ordinary shopping interpretation is not an explicit sponsor ruling.

Desk estimates on a 1-5 scale, 5 best; these are not judge scores, margins or win probabilities. C1-C5 follow section 2. None was kitchen-tested.

| ID | Chars/bytes | Ingredients | C1 | C2 | C3 | C4 | C5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 116 | 3 | 5 | 5 | 4 | 5 | 5 |
| 2 | 121 | 3 | 5 | 4 | 4 | 4 | 4 |
| 3 | 113 | 3 | 5 | 4 | 5 | 5 | 4 |
| 4 | 127 | 3 | 5 | 4 | 5 | 5 | 4 |
| 5 | 117 | 3 | 5 | 4 | 5 | 5 | 4 |
| 6 | 126 | 3 | 5 | 5 | 5 | 4 | 5 |

Winner: #6, upside-down onion tart, 126 characters/bytes. It offers a savory dish, an exact temperature and time, and a visible flip. Pastry and Parmesan supply richness within three ingredients. It edges #1 on C3, after equal C1/C2 estimates. The oven and purchased pastry lower C4; crispness remains unverified.

Runner-up: #1, caramel banana, 116 characters/bytes. Cheap ingredients, quick cooking and a sugar crust give immediate dessert appeal. It loses method precision: no heat/time cue, and banana moisture can soften the promised glassy crust. Its smaller byte count matters only after playoff results in a tie.

## 5. Build plan

Build repository `recipe-3-ingredient-20261211` at `/home/hatch/workspace/makefun/recipe-3-ingredient-20261211`. The current phase records this plan; implementation and publication follow in the build phase.

1. Inspect the target directory and Git status before creating files. Preserve existing work and follow applicable repository instructions. Use Python standard library only; no dependencies or network access at runtime.
2. Implement `main.py` with a literal UTF-8 payload, create `$MAKEFUN_OUTPUT_DIR` if needed, and write `entry.txt` deterministically without a trailing newline. Use `/output` as the fallback output directory. The exact winner is:

`Onion, puff pastry, Parmesan: bake thin onion rounds under cheese and pastry on parchment, 220C/20 min; flip into crisp tarts.`

The payload is 126 characters and 126 bytes. Do not include Markdown, a heading or surrounding quotes in the output file.

3. Add `README.md` with Python and MIT-license badges, the recipe, its three ingredients and single upside-down trick, run instructions and verification steps. Add an MIT `LICENSE` using the confirmed repository owner, not an invented identity. Add `.makefun/owner.json` with `{"wallet":"4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}`. Copy the completed `RESEARCH.md` into the repository.
4. Verify Python syntax; run with a fresh custom output directory and confirm the exact UTF-8 bytes, 126-character length, absence of CR/LF and equality across repeated runs. Manually confirm three ingredients and one trick. Check the research copy and intended file set; review `git status`, `git diff` and recent history before committing.
5. In the authorized build phase, stage intended files, commit, create or confirm the repository with `gh`, and push normally. Confirm the remote commit matches local HEAD and return the GitHub URL and full commit SHA. Submission and deployment are outside this build plan.
