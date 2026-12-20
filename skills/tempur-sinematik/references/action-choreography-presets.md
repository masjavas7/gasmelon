# Action Cinema Choreography & Stunt Presets (*The Raid* / *John Wick* / Hong Kong)

Reference presets for `skills/tempur-sinematik/SKILL.md`. Pick **one** fighting philosophy per scene and lock **biomechanics**, **contact-point camera**, **4-beat rhythm**, and **weapon grip**.

---

## 1. Non-Negotiable Combat Physics (Anti-Ragdoll Rules)

Always inject into combat prompts (or let `tools/compile_prompts.py` inject automatically for combat modes):
- `grounded weight transfer, 70/30 stance, core always engaged, clear muscle tension before strike, realistic gravity and recoil on impact, NEVER ragdoll, NEVER limp, NEVER floppy, NEVER teleport`

---

## 2. Camera & Editing Grammar for Action

1. **Camera Around Contact Point (Never Spin the Fighters):**
   - Bad: `orbit around fighters` (causes fighters to spin awkwardly in place).
   - Good: `camera and background sweep 45 degrees around the point of impact while both fighters stay rooted on their axis`.
2. **Eye-Trace Center-Frame Lock (*Mad Max* / *John Wick*):**
   - Keep the primary collision point (fist, elbow, blade guard, or torso impact) within the **center third** of the frame across consecutive beats so cuts feel seamless.
3. **Plan-Secular Medium-Full Framing:**
   - Frame full or 3/4 bodies (`medium-wide` / `wide`) during strikes and parries so weight, footwork, and distance remain 100% readable.

---

## 3. 4-Beat Fight Conversation & Rule of Three (Props)

Structure every 10s climax/duel clip as a physical conversation:
1. **Probe (0–2.5s):** Footwork, guard up, testing reach.
2. **Escalation (2.5–5.5s):** Rapid attack → parry → slip → counter chain.
3. **Setback (5.5–8.0s):** Hero takes a heavy graze, loses footing, or a prop breaks.
4. **Finisher + Aftermath (8.0–10.0s):** Decisive impact + 0.8s exhausted breath / recoil.

**Rule of Three for Environmental Props (Jackie Chan):**
- **Setup:** Show the prop (wooden pillar, lantern, bench, rope) clearly in Beat 1.
- **Execution:** Fighter uses or crashes into it in Beat 2.
- **Payoff:** Visible physical consequence (splinters, swung light, blocked path) in Beat 3.

---

## 4. Weapon & Grip Lock Formula

When any weapon or prop is used in combat, declare exact count and grip:
- `exactly ONE wooden staff held firmly with both hands at the middle third, prop geometry constant across all frames`
- `exactly ONE short blade gripped strictly behind the crossguard, never duplicating or morphing`

---

## 5. Three Ready-to-Use Action Cinema Presets

### A. Pencak Silat Corridor (*The Raid* Style)
- **Framing:** `medium-wide 35mm, locked corridor axis, deep three-layer staging`
- **Choreography:** `low diagonal silat stance, tight forearm parry into palm-heel rib strike and sweeping low leg trip; camera tracks laterally with strike momentum`
- **Sound:** `sharp cloth snap, heavy bone-on-forearm thud, concrete boot scrape`

### B. Tactical 1-vs-Many (*John Wick* / 87Eleven Style)
- **Framing:** `medium-full 35mm steadicam following hero from 45-degree rear-side angle`
- **Choreography:** `attackers enter alternating one-at-a-time from screen right while hero pivots cleanly, redirecting first attacker's momentum into second attacker; zero idle waiting`
- **Sound:** `boot pivot on wet gravel, crisp joint redirect, heavy body crash into wooden crate`

### C. Environmental Brawl (*Jackie Chan* Style)
- **Framing:** `wide 24mm–35mm deep focus showing both fighters and surrounding props`
- **Choreography:** `hero ducks under overhead swing, grabs wooden stool as shield to block second strike, pivots and shoves attacker into stacked crates; clear setup-execution-payoff`
- **Sound:** `wood splintering on impact, crates toppling, sharp exhale`
