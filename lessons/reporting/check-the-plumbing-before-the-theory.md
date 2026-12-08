# When one kind of failure dominates a measurement, replay the exact call by hand and compare both sides' contract before forming a theory.

## What happened
A model that was working normally reported itself unable to answer almost every question in an evaluation, and the class was chased for days as a gap in the system's reasoning. It was plumbing. A shared configuration builder attached a small response schema to every configuration it produced, unrelated callers inherited it, the model answered in that shape as instructed, and the real validator rejected every answer. It had happened before in another form, when a configuration still pointed at a retired model and produced tidy refusals for days.

## What changed
The exact request is captured, sent again by hand, and the response contract each side expects is written down before any domain theory. Only code that parses a reply decides its shape: the caller that validates owns the schema and attaches it to its own copy of the configuration just before the call. Every measurement taken through the broken plumbing is taken again.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
A concentrated failure still looks like a hard problem, and theories arrive faster than replays.
