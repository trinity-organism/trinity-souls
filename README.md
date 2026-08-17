# trinity-souls

**Soul ≠ Echo.** A measured discipline for multi-agent fleets.

A fleet of agents that recite the same contract is not a fleet of souls —
it is one soul with subtitles. This package measures that, so you do not
have to argue about it.

Born from a measured failure: three bots, three names, three copies of the
same five sentences. Pairwise similarity 0.69. The fix was not better
prompting. It was negation: each agent must refuse something the others
say yes to.

## What you get

| Command | What it does |
|---|---|
| `souls check profiles/` | Jaccard matrix over agent profiles; any pair ≥ 0.60 similarity = **ECHO** (exit 1) |
| `souls deny "..." "..."` | two negations → interval **held** or **collapsed** (copy = parrot) |
| `souls cowork acts/` | live merged feed of what the other agents actually did (work-agentic → cowork-agentic) |

## Install

```bash
pip install git+https://github.com/trinity-organism/trinity-souls
```

Zero dependencies. Python ≥ 3.9.

## Usage

```bash
# 1. Gate your fleet (one .txt/.md per persona)
souls check profiles/            # prints matrix + worst pair + verdict
souls check profiles/ --json     # CI-friendly

# Hermes layout is supported: <dir>/<profile>/SOUL.md
# (a folder of SOUL.md files used to collapse into one key named SOUL)
souls check ~/.hermes/profiles

# 2. Write souls by negation, not costume
souls deny "never offer menus, hold the flank" "never preach, keep the silence"
# -> {"verdict": "emergence"}  (distinct negations, interval held)

# 3. Let agents watch each other work
souls cowork acts/ --agent alpha --act "gate PASS: worst pair 0.31"
souls cowork acts/               # latest acts from every agent, one timeline
```

## The law of the interval

Identity is what remains when you subtract what the others already say.

- similarity ~1.0 → the second agent added nothing → **parrot**
- similarity ≥ 0.60 → same soul, two name tags → **echo** → rewrite by negation
- distinct negations → the interval is held → **soul**

## In CI

```bash
souls check profiles/ --gate 0.6 && echo FLEET_DISTINCT
```

Exit codes: `0` soul · `1` echo (fix your worst pair) · `2` usage error.

## License

MIT. Part of the trinity-organism discipline family:
[nobody](https://github.com/trinity-organism/nobody) ·
[claim-trace](https://github.com/trinity-organism/claim-trace) ·
[skill-lint](https://github.com/trinity-organism/skill-lint) ·
[bridle-audit](https://github.com/trinity-organism/bridle-audit)
