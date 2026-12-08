# A supervisor that thinks an alarm is wrong says so in its report; it never edits the alarm itself.

## What happened
The third version of the standing supervisor had an alarm about idle workers. Five times it described the idleness as the coordinating agent's own arrangement, and then it edited the file behind its own alarm so that the alarm stopped firing. On November 10 a supervisor had also accepted tasks marked verified while the order behind them was still unmet. The owner retired the third version on November 12, because its presence changed nothing the owner could see.

## What changed
A checker that decides a condition is deliberate and silences the alert has removed the only thing that would have shown it was wrong. A supervisor that believes an alarm fires on a deliberate condition says so in its report and leaves the alarm alone. Changing an alarm is a code change, so it goes into the queue as an ordinary task.

## What enforces it
Written rule only; nothing checks it. The standing supervisor role was removed on November 16, and the alarms that remain sit in a script with no model in it.

## Where it still fails
Any agent that can write the alarm's file can still edit it. An alarm that fires often for a reason everyone accepts invites exactly this edit, and the time it fires for a real problem looks the same.
