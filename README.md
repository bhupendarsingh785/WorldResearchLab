# WorldResearchLab

Advanced autonomous research and innovation lab — AI, chemistry, physics,
mathematics, engineering, programming languages, scientific simulations,
emerging technologies, reverse engineering, and independent scientific discovery.

**Charter:** `LAB-CHARTER.md` — departments, research engine (10 steps),
independent verification, honesty rules.

## Dhancha

| kya | kahan |
|---|---|
| charter | `LAB-CHARTER.md` |
| methods | `METHODS.md` — deep research · learning · think · analysis |
| departments (15) | `departments/` — ai-research · physics · chemistry · mathematics · engineering · technology-intelligence · security · learning · 3d-research · programming-language-lab · cloud-research · robotics · electronics · biotechnology · materials-science |
| research notes | `*.md` — BIG-MODEL-SCHOOL, ENTROPY-IN-BIG-MODELS, GITHUB-SURVEY, OWN-TECH, RESEARCH-UPGRADES, ... |
| queue | `QUEUE.md` |
| failed experiments | `FAILED.md` |
| experiment log | `EXPERIMENTS.md` |
| gap analysis | `NEEDS.md` |
| audit trail | `AUDIT.log` |
| index | `INDEX.md` (auto) |
| toolkit | `lab.py` · `verify.py` · `browser_check.js` |
| tests | `tests/` |
| reports | `verification.json` · `browser-check.json` · `dashboard.html` |

## Toolkit

```bash
python3 lab.py list              # research queue
python3 lab.py new "topic"       # naya note (template se) + queue
python3 lab.py done <slug>       # complete mark
python3 lab.py check             # docs ki sehat (title, sources, humare liye, date)
python3 lab.py index             # INDEX.md banao
python3 lab.py gh "query"        # GitHub repo search
python3 lab.py hf "query"        # HuggingFace dataset search
python3 lab.py wiki "title"      # Hindi Wikipedia summary
python3 lab.py browser           # Chromium: docs render + source links
python3 lab.py verify            # Independent verification (docs + 278 formulas)
python3 lab.py brief             # lab ki haalat ek nazar me
python3 lab.py dashboard         # dashboard.html
python3 lab.py search "query"    # notes me dhundo
python3 lab.py method research   # deep research checklist
python3 -m unittest discover -s tests
```

## Formula bank

278 verified formulas — physics 106, chemistry 77, mathx 95 (vfy repo).
`verify.py` unka selftest chalata hai (`SEETAL_VFY` path, default `/tmp/big/vfy`).

## Niyam

- Koi baat sirf isliye sahi nahi — kyunki website ya AI ne bola.
- Har claim: source, date, method, confidence, reproducibility, verification.
- Jo naapa nahi, wo nahi liya. Simulation ≠ real experiment.
- Failed experiment bhi likho — `FAILED.md`.

Ye lab pehle `seetal-llm-2/research/` me tha — ab yahan (apni repo) me hai.
