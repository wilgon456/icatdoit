# Performance

1. **Measure the untouched code.** Use the reported slow case with realistic
   data and the build users run. Repeat it enough to see the spread, and save
   the numbers, the command and the output it produced. If the request names
   no target, the target is a gain clearly larger than that spread.
2. **Name the bottleneck.** Profile or trace that same run and see where the
   time goes. Then rule out that you measured something else: a cold cache, a
   debug build, the network, the logging. Source code alone does not show it.
3. **Try remedies from cheapest to dearest and stop at the target.**
   - drop work whose result nobody uses
   - keep a result instead of computing it again
   - run it less often, or on less data
   - postpone it until it is needed
   - move it to a time when nobody is waiting
   - run independent parts at the same time
   - only then make the work itself faster
4. **Change one thing, then repeat step 1's command** with the same data on the
   same machine. Keep the change only if the gain exceeds the spread and the
   output still matches; otherwise revert it before the next attempt. Two
   changes measured together hide which one helped.
5. **Look for where the cost went.** A cache can serve stale data or grow
   without limit, and deferred work can slow the next step. Report both
   numbers, the spread and any cost that moved.
