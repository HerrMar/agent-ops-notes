# When code moves between files, match every deleted line to the destination and explain each miss.

## What happened
A masking helper, which scrubs sensitive text before diagnostic files are written, was promoted into a shared module. During the move its character-class pattern was retyped, and one member, the no-break space (U+00A0), did not survive. Text separated by that character stopped being masked on one path. Both branches were green because no test contained the character, and the reviewer saw two patterns that looked identical.

## What changed
Code is moved with tooling (cut and paste, an editor refactor, git mv for whole files), not by asking an agent to reproduce the block. Asked to move code, a model usually writes it again from its reading of the original, and the rewrite differs where nobody looks: escapes, invisible characters, ordering inside a pattern. A change that moves code lists every deleted non-blank line that has no counterpart in the destination, with a reason for each.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A line-by-line match finds lines that vanished, not lines that kept their text and changed meaning, such as a pattern moved into a context with different flags.
