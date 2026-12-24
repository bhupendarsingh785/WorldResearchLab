# Experiment log

Har experiment: hypothesis → setup → result → verdict. Naapa hua hi likha.

| # | date | experiment | result | verdict |
|---|---|---|---|---|
| 1 | 24 Dec 2026 | v2 3000 steps, 846,976 params | val 7.623 → **3.261** (ppl 26.1) | baseline |
| 2 | 24 Dec 2026 | grown from v1 (bridge, 971,904) | val 3.477 → **3.231** (ppl 25.3) | ✅ best |
| 3 | 24 Dec 2026 | big (4,972,800, dim 256, 8 layers) | val 7.641 → **3.330** (ppl 27.9) | undertrained |
| 4 | 24 Dec 2026 | **WSD** vs cosine (800 steps) | 4.0479 vs 4.2595 → **−0.2116** | ✅ default |
| 5 | 24 Dec 2026 | **QK-Norm** (800 steps) | 4.2839 vs 4.2595 → +0.0244 | ❌ off |
| 6 | 24 Dec 2026 | **EMA** tail averaging | 4.2617 vs 4.2595 → +0.0022 | ❌ neutral |
| 7 | 24 Dec 2026 | **loops=2** (weight-tied, from scratch) | 4.7422 vs 4.2447 → kharab | ❌ |
| 8 | 24 Dec 2026 | v1 → v2 bridge (zero-padding growth) | logits max diff 0.0055 (rel 5e-4) | ✅ function-preserving |
| 9 | 24 Dec 2026 | torch threads 1 / 2 / 4 | 40 / 46 / 53 ms/step | ✅ threads=1 |
| 10 | 24 Dec 2026 | data 6.26 → 14.3 MB (hinglish 151k + wiki 2,092) | 4.15M tokens | ✅ |

## Detail (naapa hua)

### #4 WSD schedule — ✅
- **Hypothesis:** WSD (warmup-stable-decay) cosine se behtar (IMU-1 paper)
- **Setup:** 800 steps, 847k params, same seed/data, schedule = wsd vs cosine
- **Result:** val 4.0479 (wsd) vs 4.2595 (cosine) → **−0.2116** (ppl 70.8 → 57.3)
- **Verdict:** default `--schedule wsd` in `scripts/train.py`

### #5 QK-Norm — ❌
- **Hypothesis:** paper (70M, 9000 steps) −0.63% train loss
- **Result:** hamare 847k / 800 steps par **+0.0244** (thoda kharab)
- **Verdict:** off by default (config flag hai)

### #7 loops=2 — ❌
- **Hypothesis:** weight-tied loop se zyada "soch"
- **Result:** 500 steps — 4.7422 vs 4.2447
- **Verdict:** from-scratch loop kharab (GLM-5.4 ne pre-trained base adapt kiya)

### #8 bridge — ✅
- **Hypothesis:** v1 weights se v2 banao (zero-padding) — function preserve
- **Result:** logits max abs diff 0.0055, relative 5e-4 (float32 noise)
- **Verdict:** bridge.py accepted; grown model train hua

### #9 threads — ✅
- **Hypothesis:** threads 4 tez (pehla naap)
- **Galti:** stuck node process 58.8% CPU
- **Sahi naap:** threads 1 = 40ms, 2 = 46ms, 4 = 53ms → **threads=1**
