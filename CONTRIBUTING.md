# Contributing

Each lesson here started as a failure. To propose one, bring the failure, told as an incident in a delivery system (build, test, merge, release, scheduling, logging, review) with no names or private data; a rule that fits in one sentence; and the mechanism that enforces it.

- One file per lesson, in the theme folder that fits best, with a kebab-case file name that is unique across all folders. If it repeats an existing lesson, improve that one instead.
- The title is the rule, as one sentence. Then four sections, in this order: `## What happened`, `## What changed`, `## What enforces it`, `## Where it still fails`. Keep it between 120 and 250 words.
- "What enforces it" names a mechanism that exists and runs: a hook, a check, a scheduler rule, a template field. A reminder is not a mechanism, and a planned or partly built one is not either. If nothing enforces the rule yet, write "Written rule only; nothing checks it." and say what would.
- Numbers need a definition and a reproducible source. Do not present an estimate as a measurement.
- Add the lesson to `lessons/README.md` and add at least one question to `tools/evalset.json` that should find it.
- Before opening a pull request, run:

```
python3 -m unittest discover -s tools
python3 -m unittest discover -s templates/hooks
python3 tools/notes_recall_check.py --require-sections
```

- Plain English, no hype, no emojis. No credentials, personal data or names of private systems.
