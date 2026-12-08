# Durable lessons are kept in one memory directory inside the repository; an agent's private memory is scratch.

## What happened
Different agents kept their own memory files on the machine they ran on. A lesson learned by one never reached another, the same mistake was made by a second agent later, and a fresh clone of the repository carried none of it.

## What changed
One directory in the repository holds project memory: lessons that should change how a new agent works here, and facts about the project that stay true. Personal preferences and the current state of a run are kept in the product's own settings and records, not in memory. Each memory file has a name and a one-line description, listed in an index that every session loads when it starts. Before and after the directory is reorganised, a recall check is run, and a question that found its note before and does not after is a regression (tools/notes_recall_check.py here is a fresh version of that check).

## What enforces it
Written rule only; nothing checks it. The index is loaded at session start, which makes it present, not obeyed.

## Where it still fails
A lesson that does not use the words an agent has in mind when it is about to make the mistake will not be found in time, and the recall check tests only the questions someone wrote down.
