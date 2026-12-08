# Before explaining behaviour from stored records, confirm the records could show the action at all, and if not, add the one missing reference.

## What happened
Several diagnoses in one day were slowed by the records, not by the system they described. A review view printed an empty value for a field that had in fact been resolved. Events carried an explicit reference to their parent record, but a downstream report joined them by directory, which worked only for older data. One run with several successful writes had stored none of its intermediate decisions, so which input produced which output could be answered only from an outside trace.

## What changed
The first question in a diagnosis is whether the records can express the action. If not, the answer names the single field, carrying no values, that would link it, and that field is added before any explanation is offered. Failure and refusal paths save their evidence before they exit. Joins use explicit references, never location or closeness in time.

## What enforces it
Written rule only; nothing checks it.

## Where it still fails
Asked why, agents still produce a confident story from nearby records. The rule makes the gap visible to a reader who asks; it does not stop the story.
