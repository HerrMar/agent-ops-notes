# Explanatory text is never a required field or a tested property, because agents fill every slot they are given.

## What happened
One screen in the product filled up with explanatory text, and the cause was structural. A shared component took a required description string, the layout expected a sentence under each heading, and a test asserted that every description had some length. Briefs that asked for "clear explanations" added more. Review removed sentences one at a time, and new ones arrived faster.

## What changed
The slot was removed, not only the text. A sentence stays on a primary screen only if a reader would act differently without it. Briefs ask for the exact names and values to show, and at most one sentence on what follows from them. Templates for briefs and pull requests have no mandatory free-text section without a reason.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Optional fields still attract text, and an agent asked to be helpful will fill them. Copy still needs a reader before merge.
