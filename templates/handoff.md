<!--
Handoff file for a coordinating session. One file per session, append-only
below section 5. Update it at every milestone; a hook injects its head after
each compaction and warns when it is more than six hours old, so keep the
first sections short and current. Timestamps come from `date -u`.
-->
# Handoff: coordinating session <n>, started <YYYY-MM-DD>

## 1. What the previous session got wrong, and what I do instead
<!-- Written from an independent review of primary records, not from the predecessor's own summary. -->
- <failure> -> <what I do instead>
- <failure> -> <what I do instead>

## 2. Takeover
- Authorised by the owner: "<owner's words>" (<time>)
- Predecessor confirmed its background scripts stopped: <yes/no, how checked>
- Predecessor no longer starts, approves, merges or releases anything.

## 3. Owner orders in force
| Ledger row | Ask (short) | Check | Due | Status |
|---|---|---|---|---|
| <id> | <...> | <...> | <...> | <...> |

## 4. Open owner decisions (do not decide)
- <question>, asked <time>, options with recommendation: <...>

## 5. State at <YYYY-MM-DDTHH:MM:SSZ>
- Release head: <commit>; previous release: <commit>; last rollback: <time or none>
- Holds: <hold id, reason, until>
- Tasks: <running> running, <ready> ready, <blocked> blocked, <waiting> waiting
- Background processes I own: <name, pid, how to stop>
- Waiter: <armed yes/no, events it wakes on>

## 6. Next steps, in order
1. <...>
2. <...>

## 7. Log (append-only)
### <YYYY-MM-DDTHH:MM:SSZ>
- <what changed, with the artifact that proves it>
