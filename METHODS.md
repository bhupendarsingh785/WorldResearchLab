# METHODS — deep research · deep learning · deep think · deep analysis

Arjun: *"ye sirf ek shabd nahin — inka matlab system ko samjhao."*

Ye chaar shabd hamesha saath aate hain. Har ek ka **matlab + steps + checklist**.
Jab bhi koi kahe "deep research karo" — neeche wala checklist chalta hai.

---

## 1. DEEP RESEARCH — sawal ka jawab dhundhna, andar tak

**Matlab:** ek sawal ka jawab — kai **independent** sources se, primary tak
jaa kar, contradiction bhi dekh kar.

**Nahi hai:** ek search · pehla result uthana · upar-upar se padhna.

**Steps**
1. Sawaal ko chhote sawalon me todo
2. **Primary source** dhundo — paper, official docs, code (blog nahi)
3. 2-3 independent sources — jo ek dusre se agree kare
4. Andar tak: summary nahi — method, numbers, limits
5. **Contradiction** dhundo — jahan sources takraate hain
6. Source level: **A** (official/paper) · **B** (acchi secondary) · **C** (blog/video)
7. Date — purani baat aaj badal gayi ho sakti hai
8. Jo nahi mila — saaf likho "nahi mila"

**Checklist:** sources ≥ 2 · primary · contradiction check · date · level · "nahi mila"

---

## 2. DEEP LEARNING — padhna nahi, apne andar badalna

**Matlab:** jo seekha wo yaad me, code me, ya behaviour me utar jaaye.
"Samajh gaya" bolna kaafi nahi — **kaam badalna** chahiye.

**Nahi hai:** ek baar padh kar aage badh jaana.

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

## 3. DEEP THINK — karne se pehle rukna

**Matlab:** kaam shuru karne se pehle sochna — asli sawaal, assumptions,
raaste, failure modes.

**Nahi hai:** pehla idea pakad kar turant code likhna.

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

## 4. DEEP ANALYSIS — tukdon me todo, naapo, ek-ek karke

**Matlab:** cheez ko hisson me todkar, har hisse ko **naap** kar, alternative
se compare karke dekhna — kahan kamzor hai.

**Nahi hai:** "lagta hai theek hai" · "mostly chal raha hai".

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
Ek bhi step chhoot gaya = adhoora.
