# Lab me kya aur chahiye — gap analysis (24 Dec 2026)

Research se: ELN (electronic lab notebook) + FAIR principles
(Findable, Accessible, Interoperable, Reusable) + audit trail.

| need | kyun | hamare paas | halat |
|---|---|---|---|
| structured metadata | reproducibility | template: Confidence · Reproducible · Verified | partial (purane notes me nahi) |
| **audit trail** | kaun kab kya kiya | — | ❌ → `AUDIT.log` (naya) |
| **search / findability** | FAIR "F" | — | ❌ → `lab.py search` (naya) |
| templates | speed | `_template.md` | ✅ |
| versioning | provenance | git | ✅ |
| backup | data loss | GitHub remote | ✅ |
| experiment log | reproducibility | `EXPERIMENTS.md` | ✅ |
| failed experiments | dobara galti na ho | `FAILED.md` | ✅ |
| verification | "verified" claim | `verify.py` + 278 formula bank | ✅ |
| browser check | render + links | `browser_check.js` | ✅ |
| queue | kaam ka track | `QUEUE.md` | ✅ |
| knowledge graph | notes ke beech rishta | — | ❌ (next) |
| evidence store (claim→source→confidence) | strong proof | partial (notes me sources) | ❌ (next) |
| reproducibility check (command chalta hai?) | dobara bana sakte hain | — | ❌ (next) |
| departments (15) | scope | `departments/` | ✅ |
| dashboard | ek nazar | `dashboard.html` | ✅ |
| source verifier (URL alive) | dead link | `browser_check.js` (7 checked) | ✅ |

## Abhi banaya (24 Dec)

1. **`AUDIT.log`** — audit trail: har lab action (new/done/check/verify/browser/dashboard)
2. **`lab.py search "query"`** — notes me dhundo (FAIR Findable)

## Agla (queue me)

- knowledge graph (notes ↔ notes)
- evidence store (claim → source → confidence)
- reproducibility check (note ka command chalta hai?)
