<!--
Printed by a session-start hook that fires after a context compaction, together
with the head of the newest handoff file and a warning if that file is more
than six hours old. Keep it short enough to be read every time.
-->
# After a compaction

1. Read the injected handoff head. If it carries a staleness warning, rebuild section 5 (state) from primary files before doing anything else.
2. List your background processes and tasks. Stop any you cannot explain, by saved process id.
3. Re-arm the waiter, and confirm it is a tracked background task.
4. Renew any hold that falls due within the next hour, or let it expire on purpose and record which.
5. Read the standing answers and the open ledger rows before asking the owner anything.
6. Append a log line to the handoff: time from `date -u`, "resumed after compaction", and what you checked.
