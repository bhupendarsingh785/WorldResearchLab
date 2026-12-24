# METHODS — deep research · deep learning · deep think · deep analysis

Arjun: *"deep ka matlab andar tak hi hota hai, gahrai se — Seetal tum bhi samjho."*

## DEEP ka matlab kya hai — pehle ye

**Deep = andar tak. Gahrai se.** Surface par rukna = deep nahi.

| surface (deep NAHI) | andar tak (deep) |
|---|---|
| pehla result | source tak — paper ka method, code ki line |
| summary | mechanism — *kaise* hota hai, *kyun* |
| "lagta hai theek hai" | number — naapa hua |
| "chal raha hai" | kahan tootta hai, kab |
| ek hi nazar | **ek-ek chij** — har hissa alag se |
| "kyun?" ek baar | "kyun?" 3 baar — root cause tak |
| shabd | matlab — shabd ke peeche kya hai |

**Deep ka test (ek line me):** kya tum bata sakte ho —
*yeh kyun sach hai · kahan se aaya · kab tootta hai?*
Teenon ka jawab nahi = abhi surface par ho.

Ye chaar shabd isi gahrai ke chaar raaste hain:

---

## 1. DEEP RESEARCH — jawab ko andar tak dhundho

**Matlab:** ek sawal ka jawab — kai **independent** sources se, **primary tak
jaa kar**, contradiction bhi dekh kar.

**Surface:** ek search, pehla result, blog ka summary.
**Andar tak:** paper ka method section · code ki line · numbers · limits.

**Steps**
1. Sawaal ko chhote sawalon me todo
2. **Primary source** dhundo — paper, official docs, code (blog nahi)
3. 2-3 independent sources — jo ek dusre se agree kare
4. **Andar tak jao** — summary nahi: method, numbers, limits
5. **Contradiction** dhundo — jahan sources takraate hain
6. Source level: **A** (official/paper) · **B** (acchi secondary) · **C** (blog/video)
7. Date — purani baat aaj badal gayi ho sakti hai
8. Jo nahi mila — saaf likho "nahi mila"

**Checklist:** sources ≥ 2 · primary · andar tak · contradiction · date · level · "nahi mila"

---

## 2. DEEP LEARNING — gahrai se samajh, apne andar badal

**Matlab:** jo seekha wo yaad me, code me, behaviour me utar jaaye.
"Samajh gaya" bolna kaafi nahi — **gahrai se samajh ke kaam badalna**.

**Surface:** padh liya, "samajh gaya", aage badh gaye.
**Andar tak:** apne shabdon me likh sakte ho · test kar sakte ho ·
naap sakte ho · kahan lagta hai bata sakte ho.

**Steps**
1. Apne shabdon me likho (copy-paste nahi)
2. Purane gyan se jodo — kahan lagta hai
3. **Test karo** — apply karo (formula · code · experiment)
4. **Naapo** — number se dekho fayda hua ya nahi
5. Memory me likho (research note + memory repo)
6. Baad me dobara check

**Checklist:** own words · linked · tested · measured · stored

**Example:** WSD — padha (IMU-1 paper) → ablation chalaya (800 steps) →
val −0.2116 → default kar diya → EXPERIMENTS.md me likha. Padha nahi, seekha.

---

## 3. DEEP THINK — soch ko andar tak le jao

**Matlab:** kaam shuru karne se pehle sochna — asli sawaal, assumptions,
raaste, failure modes. **Soch bhi surface par nahi — gahrai tak.**

**Surface:** pehla idea pakad kar turant code.
**Andar tak:** sawaal ke peeche ka sawaal · assumption todna · "kya galat ho sakta hai".

**Steps**
1. **Asli sawaal kya hai?** — shabd ke peeche ka matlab
2. Hidden assumptions kya hain?
3. **2-3 raaste** — har ek ka fayda/nuksan
4. Kya galat ho sakta hai? (failure mode)
5. Sabse **sasta test** jo sach bataye
6. Phir karo

**Checklist:** asli sawaal · assumptions · alternatives · failure mode · sasta test

**Example:** "2 CPU chahiye?" → pehle socha: kya 1 CPU poora mil raha hai?
→ `ps` me stuck node process (58.8% CPU) mila → kill → 2x tez. Naya CPU
maangne se pehle jo tha wahi wapas mila.

---

## 4. DEEP ANALYSIS — ek-ek chij, andar tak naapo

**Matlab:** cheez ko hisson me todkar, har hisse ko **naap** kar, alternative
se compare karke dekhna — kahan kamzor hai. **Ek-ek chij, andar tak.**

**Surface:** "lagta hai theek hai" · "mostly chal raha hai".
**Andar tak:** har hissa alag se · har number ke saath · root cause tak.

**Steps**
1. **Todo** — hisse (file, function, layer, step)
2. Har hisse ko **naapo** — number (val loss, ms, count)
3. **Compare** karo — alternative se
4. **Root cause** dhundo — "kyun" 3 baar poocho
5. **Weak point** dhundo — kahan sabse zyada girta hai
6. Likhो: kya naapa · kya nikla · kya bacha

**Checklist:** todos · numbers · compare · root cause · weak point · likha

**Example:** "training dheemi hai" → 139.6 ms/step naapa → threads test
(1/2/4 = 40/46/53) → root cause: stuck process + threads → 48 ms/step (2.9x).

---

## Kaun kab

| kaam | method |
|---|---|
| naya topic, jawab nahi pata | **deep research** |
| padha, yaad karna hai | **deep learning** |
| kaam shuru karne se pehle | **deep think** |
| kuch toota / dheema / "theek hai?" | **deep analysis** |

**Sab ek saath:** research → think → learn → analyse — phir kadam.
**Aur har ek me ek hi niyam: andar tak, gahrai se — surface par nahi.**
