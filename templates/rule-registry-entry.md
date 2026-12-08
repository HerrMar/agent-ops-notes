# Rule registry entry format

One registry holds every owner decision. The worker preamble and any generated
rule pages are built from it, so entries are edited here and nowhere else.
Precedence, highest first: safety rules, registry entries, the operating model,
session memory.

## Fields

| Field | Required | Meaning |
|---|---|---|
| id | yes | Stable id, never reused. A prefix may name the area, for example R for rules and S for safety. |
| words | yes | The owner's words, verbatim, with the time they were given. |
| interpretation | no | The agent's reading, on its own line, labelled as such. |
| scope | yes | What the decision covers, and explicitly what it does not. |
| expires | yes | A date, an event, or `never`. A time-bound rule without an expiry is refused. |
| supersedes | no | Ids of entries this one replaces. Those entries are marked in place, not deleted. |
| enforced_by | yes | The file that enforces it (hook, scheduler config, check, template). An entry without one is inactive. |
| status | yes | `active`, `superseded <id> <date>`, `expired <date>` or `retired <date> <reason>`. |

## Example

```
id: R-0412
words: "Schema migrations wait for my approval before they merge." (2026-10-17T21:40Z)
interpretation: Any diff that adds or edits a migration file falls into the migration approval class.
scope: Migrations in the product database. Not test fixtures, not reporting-tool databases.
expires: never
supersedes: R-0377
enforced_by: merge/approval_classes.toml, tests/merge/test_approval_classes.py
status: active
```

## Writing procedure

1. Quote the owner's words exactly, in the turn they are given.
2. Search for entries that conflict or overlap. Mark the older one superseded, with the date.
3. Change the enforcing file in the same change as the entry.
4. Add one line to the changelog: date, id, what changed.
5. If the registry gained an active entry, retire or merge another one.
