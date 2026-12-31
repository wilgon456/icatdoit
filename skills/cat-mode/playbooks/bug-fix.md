# Bug fix

1. **Make it fail on demand.** Before reading code for a cause, get one command
   or short sequence that fails on the surface where the bug was reported. If
   it will not fail, build the trigger: replay the reported input, narrow the
   conditions, widen the timing window, or log the suspect path until it
   fires. Hand it to the user only after naming what you cannot reach.
2. **Halve the search.** List the candidate causes and run the observation that
   rules out the most of them: `git bisect` from the last good commit, the
   value at a midpoint, one side of a call replaced by a fixed input. Read
   state from the running code. Repeat until one candidate is left.
3. **Show the mechanism before designing a fix.** Point at output that shows
   which input puts which state wrong, and where. Without it the cause is
   still a guess; go back to step 2.
4. **Write the regression test before the fix** when the project has a cheap
   place for one, and watch it fail for the reported reason. A test first run
   after the fix may pass without ever touching the bug. If it would need
   heavy setup, step 1's command is enough.
5. **Fix where the state first goes wrong**, not where it surfaced. A guard at
   the symptom is the fix only if the state it catches is legitimate.
   Remove the logging and every earlier attempt the evidence did not support.
