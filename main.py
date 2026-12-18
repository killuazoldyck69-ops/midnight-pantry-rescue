"""Midnight pantry rescue recipe card."""
import os

CARD = """MIDNIGHT GARLIC-CHILI NOODLES - serves 1, 10 min
INGREDIENTS (exact ratios)
- 85 g dried/instant noodles (1 pack)
- 2 tbsp neutral oil
- 3 garlic cloves, sliced (or 1 tsp garlic powder)
- 1 tsp chili flakes, 1/2 tsp black pepper
- 1 tbsp soy sauce, 1 tsp vinegar, 1 tsp sugar
- 3 tbsp hot noodle water
- Optional: 1 egg, 1 tbsp crushed peanuts

METHOD
1. Boil noodles in 750 ml water, 1 min shy of pack time. Save 3 tbsp water, drain.
2. Mix soy, vinegar, sugar in your eating bowl.
3. Oil in empty pot, medium, till shimmering. Fry garlic + chili 30-45 sec to pale gold, never brown (bitter).
4. Add noodles, sauce, noodle water. Toss high 60-90 sec till sauce clings, strands shine.
5. Taste/fix: flat? +vinegar. Harsh? pinch sugar. Sleepy? more chili. Top egg/peanuts.

PRO TIP
Bloom garlic-chili in oil, finish noodles IN sauce with starchy water. That emulsion makes it glossy and clinging, not boiled-and-splashed. One pot, no shop trip."""

def main():
    assert 600 <= len(CARD) <= 950, len(CARD)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(CARD)

if __name__ == "__main__":
    main()
